from flask import Flask, render_template_string

app = Flask(__name__)


PRODUCTS = [
    {
        'id': 1,
        'name': 'سماعات الرأس Pro Sound Z-100',
        'category': 'إلكترونيات',
        'price': 799,
        'old_price': 999,
        'image': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?q=80&w=500&auto=format&fit=crop',
        'rating': 5,
        'stock': 15,
        'tag': 'الأكثر مبيعاً'
    },
    {
        'id': 2,
        'name': 'ساعة Ultra Smart Watch v5',
        'category': 'إكسسوارات',
        'price': 1299,
        'old_price': None,
        'image': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?q=80&w=500&auto=format&fit=crop',
        'rating': 4,
        'stock': 8,
        'tag': 'جديد'
    },
    {
        'id': 3,
        'name': 'كوب قهوة حراري ذكي',
        'category': 'أدوات منزلية',
        'price': 150,
        'old_price': 199,
        'image': 'https://images.unsplash.com/photo-1577937927133-66ef06ac9ea3?q=80&w=500&auto=format&fit=crop',
        'rating': 5,
        'stock': 50,
        'tag': 'خصم لفترة محدودة'
    },
    {
        'id': 4,
        'name': 'لوحة مفاتيح ميكانيكية RGB',
        'category': 'كمبيوتر',
        'price': 450,
        'old_price': 550,
        'image': 'https://images.unsplash.com/photo-1595225405128-4c437894d0b1?q=80&w=500&auto=format&fit=crop',
        'rating': 4,
        'stock': 0,
        'tag': None
    }
]


HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>متجر فوري الرقمي | تجربة تسوق استثنائية</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: { 'cairo': ['Cairo', 'sans-serif'] },
                    colors: { 'primary': '#3b82f6', 'dark': '#0f172a' }
                }
            }
        }
    </script>
    <style>
        body { font-family: 'Cairo', sans-serif; }
        .product-card:hover .product-action-btns { opacity: 1; transform: translateY(0); }
    </style>
</head>
<body class="bg-gray-50 text-slate-900">

    <nav class="bg-white shadow-sm sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex justify-between items-center">
            <div class="flex items-center gap-8">
                <a href="#" class="text-3xl font-extrabold text-primary">فوري</a>
                <div class="hidden md:flex gap-6 text-slate-600">
                    <a href="#" class="hover:text-primary transition font-medium">الرئيسية</a>
                    <a href="#" class="hover:text-primary transition font-medium">الأقسام</a>
                    <a href="#" class="hover:text-primary transition font-medium">العروض ⚡</a>
                </div>
            </div>
            <div class="flex items-center gap-5 text-slate-600 relative">
                <button class="hover:text-primary"><i class="fas fa-search text-xl"></i></button>
                <button class="hover:text-primary"><i class="fas fa-user text-xl"></i></button>
                <button class="hover:text-primary relative" id="cart-btn">
                    <i class="fas fa-shopping-cart text-xl"></i>
                    <span id="cart-count" class="absolute -top-2 -right-3 bg-red-500 text-white text-xs rounded-full px-1.5 py-0.5">0</span>
                </button>
            </div>
        </div>
    </nav>

    <header class="bg-dark text-white py-16 px-4">
        <div class="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-10">
            <div class="md:w-1/2 text-right">
                <span class="inline-block bg-primary/20 text-primary px-4 py-1 rounded-full font-bold mb-4">عروض الشتاء ووصل حديثاً</span>
                <h1 class="text-5xl font-extrabold mb-6 leading-tight">اكتشف أحدث التقنيات بأسعار <span class="text-primary">مذهلة</span>.</h1>
                <p class="text-slate-400 text-xl mb-10">تسوق الآن واحصل على شحن مجاني لأول طلب. جودة مضمونة وتجربة مستخدم لا تُنسى.</p>
                <button class="bg-primary hover:bg-blue-600 text-white px-10 py-4 rounded-xl font-bold text-lg transition shadow-lg flex items-center gap-3">
                    تسوق الآن <i class="fas fa-arrow-left"></i>
                </button>
            </div>
            <div class="md:w-1/2">
                <img src="https://images.unsplash.com/photo-1542291026-7eec264c27ff?q=80&w=800&auto=format&fit=crop" alt="Promo" class="rounded-3xl shadow-2xl transition hover:scale-105 duration-300">
            </div>
        </div>
    </header>

    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <div class="flex justify-between items-center mb-12">
            <h2 class="text-4xl font-extrabold">المنتجات المميزة</h2>
            <div class="flex gap-3">
                <button class="bg-white border px-4 py-2 rounded-lg text-sm hover:border-primary">تصفية</button>
                <button class="bg-white border px-4 py-2 rounded-lg text-sm hover:border-primary">ترتيب حسب</button>
            </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8">
            {% for p in products %}
            <div class="product-card bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden relative transition hover:shadow-xl group">

                {% if p.tag %}
                <span class="absolute top-4 right-4 z-10 bg-emerald-500 text-white text-xs font-bold px-3 py-1 rounded-full shadow">{{ p.tag }}</span>
                {% endif %}

                {% if p.stock == 0 %}
                <span class="absolute top-4 left-4 z-10 bg-slate-500 text-white text-xs font-bold px-3 py-1 rounded-full shadow">نفد</span>
                {% endif %}

                <div class="relative overflow-hidden aspect-square">
                    <img src="{{ p.image }}" alt="{{ p.name }}" class="w-full h-full object-cover transition duration-500 group-hover:scale-110">
                    <div class="product-action-btns absolute inset-0 bg-black/40 flex items-center justify-center gap-3 opacity-0 transform translate-y-5 transition duration-300 z-10">
                        <button class="bg-white text-dark p-3 rounded-full hover:bg-primary hover:text-white transition"><i class="fas fa-eye"></i></button>
                        <button class="bg-white text-dark p-3 rounded-full hover:bg-primary hover:text-white transition"><i class="fas fa-heart"></i></button>
                    </div>
                </div>

                <div class="p-6 text-right space-y-3">
                    <p class="text-xs text-slate-400 font-medium">{{ p.category }}</p>
                    <h3 class="text-lg font-bold text-slate-800 line-clamp-2 h-14 hover:text-primary transition cursor-pointer">{{ p.name }}</h3>

                    <div class="flex items-center gap-1 text-yellow-400 text-sm">
                        {% for _ in range(p.rating) %}<i class="fas fa-star"></i>{% endfor %}
                        {% for _ in range(5 - p.rating) %}<i class="far fa-star"></i>{% endfor %}
                        <span class="text-xs text-slate-400 mr-2">(120 تقييم)</span>
                    </div>

                    <div class="flex justify-between items-center pt-3 border-t">
                        <div>
                            <span class="text-2xl font-extrabold text-slate-900">{{ p.price }} SAR</span>
                            {% if p.old_price %}
                            <span class="text-sm text-slate-400 line-through mr-2">{{ p.old_price }} SAR</span>
                            {% endif %}
                        </div>
                        {% if p.stock > 0 %}
                        <button onclick="addToCart({{ p.id }})" class="add-to-cart-btn bg-dark text-white p-3 rounded-xl hover:bg-primary transition active:scale-95" title="إضافة للسلة">
                            <i class="fas fa-shopping-bag"></i>
                        </button>
                        {% else %}
                        <button class="bg-slate-200 text-slate-500 p-3 rounded-xl cursor-not-allowed" title="غير متوفر">
                            <i class="fas fa-times"></i>
                        </button>
                        {% endif %}
                    </div>
                </div>
            </div>
            {% endfor %}
        </div>
    </main>

    <footer class="bg-slate-100 py-12 mt-16 border-t border-slate-200">
        <div class="max-w-7xl mx-auto px-4 text-center text-slate-500">
            <p class="mb-4">جميع الحقوق محفوظة © 2024 متجر فوري الرقمي.</p>
            <div class="flex justify-center gap-6 text-xl">
                <i class="fab fa-twitter hover:text-primary cursor-pointer"></i>
                <i class="fab fa-instagram hover:text-primary cursor-pointer"></i>
                <i class="fab fa-linkedin hover:text-primary cursor-pointer"></i>
            </div>
        </div>
    </footer>

    <script>
        let cartCount = 0;
        function addToCart(productId) {
            cartCount++;
            document.getElementById('cart-count').innerText = cartCount;
            // تأثير بصري سريع عند الضغط
            const btn = event.currentTarget;
            btn.classList.remove('bg-dark');
            btn.classList.add('bg-emerald-600');
            btn.innerHTML = '<i class="fas fa-check"></i>';
            setTimeout(() => {
                btn.classList.remove('bg-emerald-600');
                btn.classList.add('bg-dark');
                btn.innerHTML = '<i class="fas fa-shopping-bag"></i>';
            }, 1000);
        }
    </script>
</body>
</html>
"""


@app.route('/')
def index():

    return render_template_string(HTML_TEMPLATE, products=PRODUCTS)


if __name__ == '__main__':

    app.run(debug=True, port=5000)