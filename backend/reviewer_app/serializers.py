from rest_framework import serializers
from django.contrib.auth.models import User
from .models import CodeSnippet, CodeReview, UserProfile, IssueAnalysis


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    
    class Meta:
        model = UserProfile
        fields = ['user', 'bio', 'avatar', 'expertise', 'reviews_count', 'total_code_analyzed', 'joined_date']


class CodeReviewSerializer(serializers.ModelSerializer):
    reviewer_username = serializers.CharField(source='reviewer.username', read_only=True)
    
    class Meta:
        model = CodeReview
        fields = ['id', 'code_snippet', 'reviewer_username', 'review_text', 'severity', 'suggestions', 'quality_score', 'created_at']


class IssueAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = IssueAnalysis
        fields = ['security_issues', 'performance_issues', 'code_style_issues', 'logic_errors', 'suggestions', 'overall_quality']


class CodeSnippetSerializer(serializers.ModelSerializer):
    reviews = CodeReviewSerializer(many=True, read_only=True)
    issue_analysis = IssueAnalysisSerializer(read_only=True)
    user_username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = CodeSnippet
        fields = ['id', 'user_username', 'title', 'code_content', 'language', 'description', 'reviews', 'issue_analysis', 'created_at', 'updated_at']
