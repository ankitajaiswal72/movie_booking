from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework.views import APIView
from .models import Movie, Show, Booking
from .serializers import UserSerializer, MovieSerializer, ShowSerializer, BookingSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from django.db import transaction, IntegrityError

class SignupView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class LoginView(APIView):
    def post(self, request):
        from django.contrib.auth import authenticate
        user = authenticate(username=request.data['username'], password=request.data['password'])
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({'refresh': str(refresh), 'access': str(refresh.access_token)})
        return Response({'error': 'Invalid credentials'}, status=400)

class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class ShowListView(generics.ListAPIView):
    serializer_class = ShowSerializer
    def get_queryset(self):
        return Show.objects.filter(movie_id=self.kwargs['id'])

class BookSeatView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @transaction.atomic
    def post(self, request, id):
        seat_number = request.data.get('seat_number')
        if seat_number is None:
            return Response({'error': 'Seat number is required'}, status=400)

        try:
            seat_number = int(seat_number)
        except ValueError:
            return Response({'error': 'Seat number must be an integer'}, status=400)

        try:
            show = Show.objects.select_for_update().get(id=id)
        except Show.DoesNotExist:
            return Response({'error': 'Show not found'}, status=404)

        if seat_number < 1 or seat_number > show.total_seats:
            return Response({'error': 'Invalid seat number'}, status=400)

        # Retry mechanism for concurrent booking attempts
        max_retries = 3
        for attempt in range(max_retries):
            try:
                with transaction.atomic():
                    if Booking.objects.filter(show=show, seat_number=seat_number, status='booked').exists():
                        return Response({'error': 'Seat already booked'}, status=400)

                    booking = Booking.objects.create(
                        user=request.user,
                        show=show,
                        seat_number=seat_number,
                        status='booked'
                    )
                    return Response(BookingSerializer(booking).data, status=201)
            except IntegrityError:
                if attempt < max_retries - 1:
                    continue
                return Response({'error': 'System busy, try again'}, status=429)

        return Response({'error': 'Booking failed after retries'}, status=500)
    
class CancelBookingView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, id):
        try:
            booking = Booking.objects.get(id=id, user=request.user)
        except Booking.DoesNotExist:
            return Response({'error': 'Booking not found or unauthorized'}, status=404)

        if booking.status == 'cancelled':
            return Response({'error': 'Booking already cancelled'}, status=400)

        booking.status = 'cancelled'
        booking.save(update_fields=['status'])
        return Response({'message': 'Booking cancelled successfully'}, status=200)

class MyBookingsView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = BookingSerializer

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)
