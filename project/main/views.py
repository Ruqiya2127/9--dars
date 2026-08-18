from django.shortcuts import render, redirect
from django.http import HttpRequest
from .models import Phone, Category, Comment
from .form import CommnentForm


def index(request):
    phones = Phone.objects.all()
    categories = Category.objects.all()
    context = {"phones": phones, "categories": categories}
    return render(request, "main/index.html", context)


def phone_by_category(request, category_id):
    categories = Category.objects.all()
    phones = Phone.objects.filter(category_id=category_id)
    context = {"categories": categories, "phones": phones}
    return render(request, "main/index.html", context)


def detail(request, phone_id):
    phone = Phone.objects.get(id=phone_id)
    context = {"phone": phone}
    return render(request, "main/detail.html", context)


def detail(request: HttpRequest, phone_id):
    phone = Phone.objects.get(id=phone_id)
    comments = Comment.objects.filter(phone_id=phone_id)
    context = {"phone": phone, "comments": comments}
    return render(request, "main/detail.html", context)


def save_comment(request: HttpRequest, phone_id):
    if request.user.is_authenticated:
        if request.method == "POST":
            form = CommnentForm(data=request.POST)
            if form.is_valid():
                phone = Phone.objects.get(id=phone_id)
                comment = Comment.objects.filter(text= form.cleaned_data.get("text"), phone= phone, user = request.user)
            else:
                print("Harflar miqdori belgilangandan ko'p")
            return redirect('detail', phone_id=phone_id)
        else:
            return redirect('home')
    else:
        print("Login qiling")
        return redirect('home')

def update_comment(request, comment_id):
    comment = Comment.objects.get(comment_id =comment_id)
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = CommnentForm(data=request.POST)
            if form.is_valid():
                comment.text= form.cleaned_data.get("text")
                comment.save()
                return redirect ('detail', phone_id = comment.phone_id)
            else:
                form = CommnentForm(initial={'text': comment.text})
            context={
                'form':form
            }
            return render(request, 'main/comment_update.html', context)
        else:
            print ("Login qiling")
            return redirect('home')
def delete_comment(request, comment_id):
    comment = Comment.objects.get(id=comment_id)
    if request.user.is_authenticated and request.user == comment.user or request.user.is_superuser:
        phone_id = comment.phone_id
        if request.method == 'POST':
            comment.delete()
            return redirect('detail', phone_id = phone_id)
        else:
            return redirect(request, 'main/confirm_delete.html')
    else:
        print("Login qiling")
        return redirect ('home')


