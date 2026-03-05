#!/usr/bin/env python

# Fix departments.html template
file_path = 'hospitalmangmentapp/templates/departments.html'

with open(file_path, 'r', encoding='utf-8') as file:
    content = file.read()

# Fix all static tag issues
replacements = [
    ("{% static 'img/favicon.png' %}", "{% static 'img/favicon.png' %}"),
    ("{% static 'img/apple-touch-icon.png' %}", "{% static 'img/apple-touch-icon.png' %}"),
    ("{% static 'vendor/bootstrap/css/bootstrap.min.css' %}", "{% static 'vendor/bootstrap/css/bootstrap.min.css' %}"),
    ("{% static 'vendor/bootstrap-icons/bootstrap-icons.css' %}", "{% static 'vendor/bootstrap-icons/bootstrap-icons.css' %}"),
    ("{% static 'vendor/aos/aos.css' %}", "{% static 'vendor/aos/aos.css' %}"),
    ("{% static 'vendor/fontawesome-free/css/all.min.css' %}", "{% static 'vendor/fontawesome-free/css/all.min.css' %}"),
    ("{% static 'vendor/swiper/swiper-bundle.min.css' %}", "{% static 'vendor/swiper/swiper-bundle.min.css' %}"),
    ("{% static 'vendor/glightbox/css/glightbox.min.css' %}", "{% static 'vendor/glightbox/css/glightbox.min.css' %}"),
    ("{% static 'css/main.css' %}", "{% static 'css/main.css' %}"),
    ("{% static 'img/health/cardiology-2.webp' %}", "{% static 'img/health/cardiology-2.webp' %}"),
    ("{% static 'img/health/dermatology-3.webp' %}", "{% static 'img/health/dermatology-3.webp' %}"),
    ("{% static 'img/health/neurology-4.webp' %}", "{% static 'img/health/neurology-4.webp' %}"),
    ("{% static 'img/health/orthopedics-4.webp' %}", "{% static 'img/health/orthopedics-4.webp' %}"),
    ("{% static 'img/health/pediatrics-2.webp' %}", "{% static 'img/health/pediatrics-2.webp' %}"),
    ("{% static 'vendor/bootstrap/js/bootstrap.bundle.min.js' %}", "{% static 'vendor/bootstrap/js/bootstrap.bundle.min.js' %}"),
    ("{% static 'vendor/php-email-form/validate.js' %}", "{% static 'vendor/php-email-form/validate.js' %}"),
    ("{% static 'vendor/aos/aos.js' %}", "{% static 'vendor/aos/aos.js' %}"),
    ("{% static 'vendor/purecounter/purecounter_vanilla.js' %}", "{% static 'vendor/purecounter/purecounter_vanilla.js' %}"),
    ("{% static 'vendor/swiper/swiper-bundle.min.js' %}", "{% static 'vendor/swiper/swiper-bundle.min.js' %}"),
    ("{% static 'vendor/imagesloaded/imagesloaded.pkgd.min.js' %}", "{% static 'vendor/imagesloaded/imagesloaded.pkgd.min.js' %}"),
    ("{% static 'vendor/isotope-layout/isotope.pkgd.min.js' %}", "{% static 'vendor/isotope-layout/isotope.pkgd.min.js' %}"),
    ("{% static 'vendor/glightbox/js/glightbox.min.js' %}", "{% static 'vendor/glightbox/js/glightbox.min.js' %}"),
    ("{% static 'js/main.js' %}", "{% static 'js/main.js' %}"),
    ("{% url 'index' %}", "{% url 'index' %}"),
    ("{% static 'img/logo.webp' %}", "{% static 'img/logo.webp' %}"),
]

for old, new in replacements:
    content = content.replace(old, new)

with open(file_path, 'w', encoding='utf-8') as file:
    file.write(content)

print("Fixed departments.html template")
