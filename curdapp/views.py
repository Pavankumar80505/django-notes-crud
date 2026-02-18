from django.shortcuts import get_object_or_404, render,redirect
from .models import add_notes


# Create your views here.
def curd(request):
    add=add_notes.objects.all()
    return render(request,'curd.html',{'add':add})

def addnote(request):
    if request.method=='POST':
        title=request.POST['text'] 
        content=request.POST['textarea']
        add=add_notes.objects.create(title=title,content=content)
        add.save()
        return redirect('/')
    else:
        return render(request,'AddNote.html')   

def delet(request,pk):
    dele=get_object_or_404(add_notes,pk=pk)
    dele.delete()
    return redirect('/')

def upd(request,pk):
    add=get_object_or_404(add_notes,pk=pk)
    if request.method=='POST':
        add.title=request.POST.get('text')
        add.content=request.POST.get('textarea')
        add.save()
        return redirect('/')
    return  render(request,'update.html',{'add':add})