from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Cart, Order
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q

def book_list(request):
    query = request.GET.get('q')

    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | Q(author__icontains=query)
        )
    else:
        books = Book.objects.all()

    return render(request, 'book_list.html', {'books': books})

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'signup.html')

def user_login(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)

            # 🔥 IMPORTANT LINE
            next_url = request.GET.get('next')

            if next_url:
                return redirect(next_url)   # go to cart or previous page
            else:
                return redirect('book_list')  # default home

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


# 📚 View Books
def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})


# ➕ Add Book
def add_book(request):
    if request.method == 'POST':
        Book.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            price=request.POST['price'],
            image=request.FILES['image']
        )
        return redirect('book_list')
    return render(request, 'add_book.html')


# ✏️ Update Book
def update_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.price = request.POST['price']

        if request.FILES.get('image'):
            book.image = request.FILES['image']

        book.save()
        return redirect('book_list')

    return render(request, 'update_book.html', {'book': book})


# ❌ Delete Book
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('book_list')


# 🛒 Add to Cart
@login_required
def add_to_cart(request, id):
    book = Book.objects.get(id=id)

    Cart.objects.create(
        user=request.user,   # ✅ must be logged in user
        book=book
    )

    return redirect('view_cart')

# 🛒 View Cart

@login_required
def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = sum(item.total_price() for item in cart_items)

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })

# ✅ Place Order
@login_required
def place_order(request):
    cart_items = Cart.objects.filter(user=request.user)

    for item in cart_items:
        Order.objects.create(
            user=request.user,
            book=item.book,
            quantity=item.quantity
        )

    cart_items.delete()

    return render(request, 'order_success.html')


# Increase quantity
def increase_qty(request, id):
    item = get_object_or_404(Cart, id=id)
    item.quantity += 1
    item.save()
    return redirect('view_cart')


# Decrease quantity
def decrease_qty(request, id):
    item = get_object_or_404(Cart, id=id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('view_cart')


# Remove item
def remove_from_cart(request, id):
    item = get_object_or_404(Cart, id=id)
    item.delete()
    return redirect('view_cart')

def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = sum(item.total_price() for item in cart_items)

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })