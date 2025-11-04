from django.shortcuts import render, get_object_or_404, redirect
from .models import Photo
from .forms import PhotoForm

def photo_list(request):
    photos = Photo.objects.all()
    return render(request, 'photo/photo_list.html', {'photos': photos}) 

def photo_detail(request, pk):
    photo = get_object_or_404(Photo, pk=pk)
    return render(request, 'photo/photo_detail.html', {'photo': photo})

def photo_post(request):
    if request.method == "POST":
        form = PhotoForm(request.POST)
        if form.is_valid():
            photo = form.save(commit=False) # false -> DB에 바로 저장하지 않고 객체만 생성
            photo.save() # DB에 저장
            return redirect('photo_detail', pk=photo.pk)
    else:
        form = PhotoForm() # 빈 폼으로 새롭게 해당 페이지로 들어온 사용자 맞이
    return render(request, 'photo/photo_post.html', {'form': form}) # 사용자가 입력할 수 있는 화면 표시


def photo_edit(request, pk):
    photo = get_object_or_404(Photo, pk=pk)
    if request.method == "POST":
        form = PhotoForm(request.POST, instance=photo)
        if form.is_valid():
            photo = form.save(commit=False) 
            photo.save()
            return redirect('photo_detail', pk=photo.pk)
    else:
        form = PhotoForm(instance=photo) 
    return render(request, 'photo/photo_post.html', {'form': form}) 
