from django.db import models

class NavbarLink(models.Model):
    name = models.CharField(max_length=30)
    url = models.CharField(max_length=100, blank=True)
    has_dropdown = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class DropdownOption(models.Model):
    navbar_link = models.ForeignKey(NavbarLink, related_name='dropdown_options', on_delete=models.CASCADE)
    name = models.CharField(max_length=30)
    url = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.navbar_link.name} - {self.name}"

class BannerSection(models.Model):
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=255)
    button_text = models.CharField(max_length=30)
    button_url = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

class SliderImage(models.Model):
    image = models.ImageField(upload_to='slider/')
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Slider {self.order}"

from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    is_top_rated = models.BooleanField(default=False)

    # optional overall meta
    product_type = models.CharField(
        max_length=10,
        choices=[('veg', 'Veg'), ('nonveg', 'Non Veg')],
        default='veg'
    )
    category = models.CharField(
        max_length=10,
        choices=[('blended', 'Blended'), ('organic', 'Organic'), ('regional', 'Regional')],
        default='blended'
    )

    def __str__(self):
        return self.name


class ProductVariant(models.Model):
    product = models.ForeignKey(Product, related_name='variants', on_delete=models.CASCADE)
    size_label = models.CharField(max_length=20)  # e.g. "100g", "250g"
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    is_default = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0)  # 4.5 etc.

    def __str__(self):
        return f"{self.product.name} - {self.size_label}"

    class Meta:
        ordering = ['order']

class PopularProduct(models.Model):
    title = models.CharField(max_length=200)
    location = models.CharField(max_length=100)  # e.g. "Agra", "Andhra", etc.
    highlight = models.CharField(max_length=100) # e.g. "Famous Petha From AGRA"
    description = models.CharField(max_length=200)
    image = models.ImageField(upload_to='popular_products/')
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.title} ({self.location})"

    class Meta:
        ordering = ['order']

class DietaryProduct(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='dietary_products/')
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['order']

class FooterSection(models.Model):
    title = models.CharField(max_length=120)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['order']

class FooterLink(models.Model):
    section = models.ForeignKey(FooterSection, related_name='links', on_delete=models.CASCADE)
    text = models.CharField(max_length=150)
    url = models.CharField(max_length=250, blank=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.section.title}: {self.text}"

    class Meta:
        ordering = ['order']

class FooterContact(models.Model):
    line = models.CharField(max_length=200)
    icon = models.ImageField(upload_to='footer_icons/', blank=True)

    def __str__(self):
        return self.line

class FooterSocialIcon(models.Model):
    icon = models.ImageField(upload_to='footer_social/')
    url = models.CharField(max_length=250)

    def __str__(self):
        return self.url

class Article(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    slug = models.SlugField(unique=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

class ArticleSection(models.Model):
    article = models.ForeignKey(Article, related_name='sections', on_delete=models.CASCADE)
    heading = models.CharField(max_length=220, blank=True)
    content = models.TextField(blank=True)  # allow lists, html, or plain as needed
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.article.title} - {self.heading or 'Section'}"

    class Meta:
        ordering = ['order']

class ArticleImage(models.Model):
    article = models.ForeignKey(Article, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='article_images/')
    caption = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.article.title} Image"

    class Meta:
        ordering = ['order']
