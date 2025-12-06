from django.shortcuts import render,redirect
from .models import Posts,blogcomment,blogreplies
import json
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

def register(request):
    if request.method=="POST":
        username=request.POST.get("username")
        email=request.POST.get("gmail")
        pass1=request.POST.get("pass1")
        pass2=request.POST.get("pass2")

        if pass1!=pass2:
            return redirect("/sign/")
    
        myuser=User.objects.create_user(username,email,pass1)
        myuser.save()
    

    return render(request,"blog/register.html")

def loged(request):
    if request.method=="POST":
        logeduser=request.POST.get("loganame")
        logedpass=request.POST.get("logapass")

        user=authenticate(username=logeduser,password=logedpass)
        if user is not None:
            login(request,user)
            return redirect("/blog/")
    return render(request,"blog/login.html")
def home(request):
    return render(request,"blog/home.html")
def blogs(request):
    posts=Posts.objects.all()
    params={'post':posts}
    return render(request,"blog/blogs.html",params)
def search(request):
    if request.method=="POST":
        query=request.POST.get("query")
        post=Posts.objects.filter(title__icontains=query)
        parms={'post':post}
        return render(request,"blog/search.html",parms)
    return render(request,"blog/search.html",{"post":[]})
def logedout(request):
    logout(request)
    return render(request,"blog/login.html")
def blogpost(request,id):
    if request.method=="POST":
        comment_box=request.POST.get("comment-box")
        reply_boxes=request.POST.get("reply-box")
        user=request.user
        
        jackpot=id-1
        box_reply=request.POST.get("rly")
        


        if reply_boxes is None and comment_box is not None:
            comment_blog=blogcomment(blognumber=jackpot,username=user,user_comment=comment_box)
            comment_blog.save()
        elif reply_boxes is not None and comment_box is None and reply_boxes!="":
            reply_blog=blogreplies(comment_number=box_reply,blognumber=jackpot,username=user,user_comment=reply_boxes)
            reply_blog.save()
        elif reply_boxes is None or comment_box is None and comment_box!="":
            return redirect(f"/blog/blogpost-{jackpot}/")
        else:
            reply_blog=blogreplies(comment_number=box_reply,blognumber=jackpot,username=user,user_comment=reply_boxes)
            reply_blog.save()
            comment_blog=blogcomment(blognumber=jackpot,username=user,user_comment=comment_box)
            comment_blog.save()
        
        return redirect(f"/blog/blogpost-{jackpot}/")

    
    
    


    post=Posts.objects.all()
    jacky=id
    id=id-1
    if id>len(post) or id<0:
        return redirect("/blog/")
    
    poster=post[id]

    blog_replies=blogreplies.objects.filter(blognumber__icontains=jacky)
    
    reply_ghost=[]
    blogcom=blogcomment.objects.filter(blognumber__icontains=jacky)
    for i in blogcom:
        reply_len=0
        for j in blog_replies:
            if i.id==j.comment_number:
                reply_len+=1
        reply_ghost.append(reply_len)
    

    

    comment_count=len(blogcom)
    

    bloppers={"post":poster,"id":jacky+1,
              "blogcom":blogcom,"comment_count":comment_count,"blog_replies":blog_replies,"reply_id":jacky,
              "reply_ghost":json.dumps(reply_ghost)}
    return render(request,"blog/blogpost.html",bloppers)
