from django.contrib import admin
from .models import Author, Category, Book, Post, Comment  

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 1

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "body", "created_at")
    inlines = [CommentInline]
    search_fields = ("title", "body")
    list_filter = ("created_at",)
    ordering = ("-created_at",)

# Register Author model
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

# Register Category model
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

# Register Book model
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    # Display these fields in the list view
    list_display = ('title', 'author', 'published_date', 'get_category_names_list')
    # Allow filtering by these fields
    list_filter = ('categories', 'published_date')
    # Allow searching by title and author's name
    search_fields = ('title', 'author__name')
    # Use horizontal filter for ManyToMany field (categories)
    filter_horizontal = ('categories',)

    # Custom method to display categories in the list view (for readability)
    @admin.display(description='Categories')
    def get_category_names_list(self, obj):
        return obj.get_category_names()
