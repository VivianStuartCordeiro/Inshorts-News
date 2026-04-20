from django.contrib import admin
from django.utils.html import format_html
from .models import Article, Category, Bookmark, Like, UserPreference


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon', 'color', 'order']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order']


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title_short', 'category', 'source_name', 'published_at', 'views', 'is_published', 'is_featured']
    list_filter = ['category', 'is_published', 'is_featured', 'source_type', 'published_at']
    search_fields = ['title', 'short_description', 'source_name']
    list_editable = ['is_published', 'is_featured']
    date_hierarchy = 'published_at'
    readonly_fields = ['views', 'created_at', 'updated_at', 'word_count_display', 'image_preview']
    fieldsets = (
        ('Content', {
            'fields': ('title', 'short_description', 'full_content', 'word_count_display')
        }),
        ('Media', {
            'fields': ('image', 'image_url', 'image_preview')
        }),
        ('Classification', {
            'fields': ('category', 'source_name', 'source_url', 'source_type', 'author')
        }),
        ('Publishing', {
            'fields': ('is_published', 'is_featured', 'published_at')
        }),
        ('Stats', {
            'fields': ('views', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def title_short(self, obj):
        return obj.title[:60] + '...' if len(obj.title) > 60 else obj.title
    title_short.short_description = 'Title'

    def word_count_display(self, obj):
        count = obj.word_count()
        color = 'green' if count <= 60 else 'red'
        return format_html('<span style="color:{}">{} words</span>', color, count)
    word_count_display.short_description = 'Word Count'

    def image_preview(self, obj):
        url = obj.get_image()
        if url:
            return format_html('<img src="{}" style="max-height:100px; max-width:200px;" />', url)
        return '-'
    image_preview.short_description = 'Preview'


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ['user', 'article_short', 'created_at']
    list_filter = ['created_at']

    def article_short(self, obj):
        return str(obj.article)[:60]
    article_short.short_description = 'Article'


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'article', 'created_at']


@admin.register(UserPreference)
class UserPreferenceAdmin(admin.ModelAdmin):
    list_display = ['user', 'dark_mode']
    filter_horizontal = ['preferred_categories']


# Customize admin site
admin.site.site_header = '⚡ Inshorts Admin'
admin.site.site_title = 'Inshorts'
admin.site.index_title = 'News Management'
