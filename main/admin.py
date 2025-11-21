from django.contrib import admin
from .models import NavbarLink, DropdownOption, BannerSection, SliderImage
from .models import NavbarLink, DropdownOption, BannerSection, SliderImage, Product

class DropdownOptionInline(admin.TabularInline):
    model = DropdownOption
    extra = 1

class NavbarLinkAdmin(admin.ModelAdmin):
    inlines = [DropdownOptionInline]
    list_display = ['name', 'has_dropdown', 'order']
    ordering = ['order']

class BannerSectionAdmin(admin.ModelAdmin):
    list_display = ['title', 'subtitle', 'order']
    ordering = ['order']

class SliderImageAdmin(admin.ModelAdmin):
    list_display = ['order', 'image']
    ordering = ['order']

admin.site.register(NavbarLink, NavbarLinkAdmin)
admin.site.register(BannerSection, BannerSectionAdmin)
admin.site.register(SliderImage, SliderImageAdmin)

# existing admin classes...
from .models import Product, ProductVariant

class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'product_type', 'category', 'is_top_rated')
    list_filter = ('product_type', 'category', 'is_top_rated')
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductVariantInline]

from .models import PopularProduct, DietaryProduct

@admin.register(PopularProduct)
class PopularProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'order')
    ordering = ('order',)

@admin.register(DietaryProduct)
class DietaryProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    ordering = ('order',)

from .models import FooterSection, FooterLink, FooterContact, FooterSocialIcon

class FooterLinkInline(admin.TabularInline):
    model = FooterLink
    extra = 1

@admin.register(FooterSection)
class FooterSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    inlines = [FooterLinkInline]
    ordering = ('order',)

@admin.register(FooterContact)
class FooterContactAdmin(admin.ModelAdmin):
    list_display = ('line',)

@admin.register(FooterSocialIcon)
class FooterSocialIconAdmin(admin.ModelAdmin):
    list_display = ('url',)

from .models import Article, ArticleSection, ArticleImage

class ArticleSectionInline(admin.StackedInline):
    model = ArticleSection
    extra = 1

class ArticleImageInline(admin.TabularInline):
    model = ArticleImage
    extra = 1

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'order')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ArticleSectionInline, ArticleImageInline]
    ordering = ('order',)
