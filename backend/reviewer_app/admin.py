from django.contrib import admin
from .models import CodeSnippet, CodeReview, IssueAnalysis, UserProfile


@admin.register(CodeSnippet)
class CodeSnippetAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'language', 'created_at')
    search_fields = ('title', 'user__username')
    list_filter = ('language', 'created_at')


@admin.register(CodeReview)
class CodeReviewAdmin(admin.ModelAdmin):
    list_display = ('code_snippet', 'reviewer', 'severity', 'quality_score', 'created_at')
    search_fields = ('code_snippet__title', 'reviewer__username')
    list_filter = ('severity', 'created_at')


@admin.register(IssueAnalysis)
class IssueAnalysisAdmin(admin.ModelAdmin):
    list_display = ('code_snippet', 'overall_quality', 'analyzed_at')
    search_fields = ('code_snippet__title',)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'expertise', 'reviews_count', 'joined_date')
    search_fields = ('user__username', 'expertise')
