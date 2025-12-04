from allauth.socialaccount.providers.dummy.views import authenticate

from .models import (UserProfile,Country,Director , Actor ,Genre ,Movie ,
                     MovieLanguages ,Moments ,Rating ,Favorite ,FavoriteMovie , History)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken


class UserProfileRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username','email', 'password', 'first_name', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class UserProfileLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileRatingSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name']



class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id','country_name']



class DirectorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name']



class ActorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']


class GenreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']


class MovieListSerializers(serializers.ModelSerializer):
    year = serializers.DateField(format= '%Y')
    country = CountrySerializers(many= True)
    genre = GenreSerializers(many= True)
    class Meta:
        model = Movie
        fields = ['id','movie_name','year','country','genre']

class CountryDetailSerializers(serializers.ModelSerializer):
    country_movie = MovieListSerializers(many=True,read_only=True)
    class Meta:
        model = Country
        fields = ['country_name','country_movie']

class DirectorDetailSerializers(serializers.ModelSerializer):
    director_movie = MovieListSerializers(many=True,read_only=True)
    age = serializers.DateField(format('%d-%m-%Y'))
    class Meta:
        model = Director
        fields = ['director_name','bio','age','director_image','director_movie']


class GenreDetailSerializers(serializers.ModelSerializer):
    genre_movie = MovieListSerializers(many = True ,read_only=True)
    class Meta:
        model = Genre
        fields = ['genre_name','genre_movie']


class ActorDetailSerializers(serializers.ModelSerializer):
    actor_movie = MovieListSerializers(many=True , read_only=True)
    class Meta:
        model = Actor
        fields = ['actor_name','actor_image','bio','age','actor_movie']



class MomentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = ['movie_moments']

class MovieLanguageSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['language','video']

class RatingSerializers(serializers.ModelSerializer):
    user = UserProfileRatingSerializers()
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    class Meta:
        model = Rating
        fields = ['id','user','parent','stars','text','created_date']


class MovieDetailSerializers(serializers.ModelSerializer):
    year = serializers.DateField(format('%d-%m-%Y'))
    country = CountrySerializers(many=True)
    director = DirectorSerializers(many= True)
    actor = ActorSerializers(many= True)
    genre = GenreSerializers(many=True)
    movie_frames = MomentsSerializers(many= True , read_only= True)
    movie_videos = MovieLanguageSerializers(many= True , read_only= True)
    movie_ratings = RatingSerializers(many= True , read_only= True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['movie_name','year','country','director','actor','genre','types',
                  'movie_time','movie_trailer','description','movie_frames',
                  'movie_videos','movie_ratings','get_count_people','get_avg_rating']


    def get_avg_rating(self,obj):
        return obj.avg_rating()

    def get_count_people(self,obj):
        return obj.count_people()



class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteMovieSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'

class HistorySerializers(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'