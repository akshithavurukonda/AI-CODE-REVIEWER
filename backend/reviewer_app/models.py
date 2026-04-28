from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class CodeSnippet(models.Model):
    LANGUAGE_CHOICES = (
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
        ('java', 'Java'),
        ('cpp', 'C++'),
        ('csharp', 'C#'),
        ('php', 'PHP'),
        ('ruby', 'Ruby'),
        ('go', 'Go'),
        ('rust', 'Rust'),
        ('typescript', 'TypeScript'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='code_snippets')
    title = models.CharField(max_length=255)
    code_content = models.TextField()
    language = models.CharField(max_length=20, choices=LANGUAGE_CHOICES)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class CodeReview(models.Model):
    SEVERITY_CHOICES = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    )
    
    code_snippet = models.ForeignKey(CodeSnippet, on_delete=models.CASCADE, related_name='reviews')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_given')
    review_text = models.TextField()
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    suggestions = models.TextField(blank=True, null=True)
    quality_score = models.IntegerField(default=50)  # 0-100
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Review of {self.code_snippet.title}"


class IssueAnalysis(models.Model):
    code_snippet = models.OneToOneField(CodeSnippet, on_delete=models.CASCADE, related_name='issue_analysis')
    security_issues = models.TextField(blank=True, null=True)
    performance_issues = models.TextField(blank=True, null=True)
    code_style_issues = models.TextField(blank=True, null=True)
    logic_errors = models.TextField(blank=True, null=True)
    suggestions = models.TextField(blank=True, null=True)
    overall_quality = models.IntegerField(default=50)
    analyzed_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Analysis of {self.code_snippet.title}"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    expertise = models.CharField(max_length=255, blank=True, null=True)
    reviews_count = models.IntegerField(default=0)
    total_code_analyzed = models.IntegerField(default=0)
    joined_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} Profile"
