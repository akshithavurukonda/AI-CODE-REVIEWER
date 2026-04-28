from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.db.models import Q, Count, Avg
import json
import re

from .models import CodeSnippet, CodeReview, IssueAnalysis, UserProfile
from .serializers import CodeSnippetSerializer, CodeReviewSerializer, UserProfileSerializer
from .ai_analyzer import analyze_code


def index(request):
    """Home page view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'index.html')


def login_view(request):
    """Login page and logic"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    
    return render(request, 'login.html')


def register_view(request):
    """Register page and logic"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        if password != password_confirm:
            return render(request, 'register.html', {'error': 'Passwords do not match'})
        
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})
        
        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {'error': 'Email already exists'})
        
        user = User.objects.create_user(username=username, email=email, password=password)
        # UserProfile is automatically created by the post_save signal in apps.py
        
        login(request, user)
        return redirect('dashboard')
    
    return render(request, 'register.html')


@login_required(login_url='login')
def dashboard_view(request):
    """Dashboard view with user's code snippets and reviews"""
    user_snippets = CodeSnippet.objects.filter(user=request.user)
    recent_reviews = CodeReview.objects.filter(code_snippet__user=request.user)[:5]
    
    stats = {
        'total_snippets': user_snippets.count(),
        'total_reviews': recent_reviews.count(),
        'avg_quality': CodeReview.objects.filter(code_snippet__user=request.user).aggregate(Avg('quality_score'))['quality_score__avg'] or 0,
    }
    
    context = {
        'snippets': user_snippets,
        'recent_reviews': recent_reviews,
        'stats': stats,
        'user_profile': request.user.profile if hasattr(request.user, 'profile') else None,
    }
    
    return render(request, 'dashboard.html', context)


@login_required(login_url='login')
def logout_view(request):
    """Logout view"""
    logout(request)
    return redirect('index')


# API Views
@api_view(['POST'])
@permission_classes([AllowAny])
def api_register(request):
    """API endpoint for registration"""
    try:
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        
        if User.objects.filter(username=username).exists():
            return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)
        
        if User.objects.filter(email=email).exists():
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)
        
        user = User.objects.create_user(username=username, email=email, password=password)
        UserProfile.objects.create(user=user)
        
        return Response({'message': 'User created successfully'}, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def api_login(request):
    """API endpoint for login"""
    try:
        username = request.data.get('username')
        password = request.data.get('password')
        
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return Response({
                'message': 'Login successful',
                'user_id': user.id,
                'username': user.username,
                'email': user.email
            }, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_user_profile(request):
    """Get user profile"""
    try:
        profile = request.user.profile
        serializer = UserProfileSerializer(profile)
        return Response(serializer.data)
    except:
        return Response({'error': 'Profile not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST', 'GET'])
@permission_classes([IsAuthenticated])
def api_code_snippets(request):
    """Create or get code snippets"""
    if request.method == 'POST':
        try:
            data = request.data
            snippet = CodeSnippet.objects.create(
                user=request.user,
                title=data.get('title'),
                code_content=data.get('code_content'),
                language=data.get('language'),
                description=data.get('description', '')
            )
            
            # Trigger AI analysis
            analysis_result = analyze_code(snippet)
            
            serializer = CodeSnippetSerializer(snippet)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    else:
        snippets = CodeSnippet.objects.filter(user=request.user)
        serializer = CodeSnippetSerializer(snippets, many=True)
        return Response(serializer.data)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def api_code_snippet_detail(request, pk):
    """Get, update or delete a specific code snippet"""
    try:
        snippet = CodeSnippet.objects.get(pk=pk, user=request.user)
    except CodeSnippet.DoesNotExist:
        return Response({'error': 'Snippet not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = CodeSnippetSerializer(snippet)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        try:
            snippet.title = request.data.get('title', snippet.title)
            snippet.code_content = request.data.get('code_content', snippet.code_content)
            snippet.language = request.data.get('language', snippet.language)
            snippet.description = request.data.get('description', snippet.description)
            snippet.save()
            
            serializer = CodeSnippetSerializer(snippet)
            return Response(serializer.data)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        snippet.delete()
        return Response({'message': 'Snippet deleted'}, status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def api_review_code(request, pk):
    """Create a review for a code snippet"""
    try:
        snippet = CodeSnippet.objects.get(pk=pk)
        data = request.data
        
        review = CodeReview.objects.create(
            code_snippet=snippet,
            reviewer=request.user,
            review_text=data.get('review_text'),
            severity=data.get('severity'),
            suggestions=data.get('suggestions', ''),
            quality_score=data.get('quality_score', 50)
        )
        
        serializer = CodeReviewSerializer(review)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_reviews(request, pk):
    """Get all reviews for a code snippet"""
    try:
        reviews = CodeReview.objects.filter(code_snippet__pk=pk)
        serializer = CodeReviewSerializer(reviews, many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_dashboard_stats(request):
    """Get dashboard statistics"""
    try:
        user_snippets = CodeSnippet.objects.filter(user=request.user)
        user_reviews = CodeReview.objects.filter(code_snippet__user=request.user)
        
        stats = {
            'total_snippets': user_snippets.count(),
            'total_reviews': user_reviews.count(),
            'avg_quality': user_reviews.aggregate(Avg('quality_score'))['quality_score__avg'] or 0,
            'languages': list(user_snippets.values_list('language', flat=True).distinct()),
        }
        
        return Response(stats)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
