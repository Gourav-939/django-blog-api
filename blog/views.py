from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Category, Comment
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from .serializers import PostSerializer, RegisterSerializer
from rest_framework.authtoken.models import Token




# Create your views here.


def home(request):
    posts = Post.objects.all()
    return render(request, 'blog/home.html', {'posts': posts})




def post_detail(request, id):
    post = Post.objects.get(id=id)
    
    if request.method == "POST":
        content = request.POST.get('content')
        
        Comment.objects.create(
            post=post,
            user=request.user,
            content=content
        )
    
    comments = Comment.objects.filter(post=post)
    
    return render(
        request, 'blog/post_detail.html',
        {
            'post': post,
            'comments': comments
        }
    )




@login_required
def create_post(request):
    
    categories = Category.objects.all()
    
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        
        category = Category.objects.get(id=category_id)
        
        Post.objects.create(
            title = title,
            content = content,
            category = category,
            author = request.user
        )
        
        return redirect('home')
    
    
    return render(request, 'blog/create_post.html', {'categories': categories})




def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.object.create_user(
            username=username,
            password=password
        )
        
        login(request, user)
        
        return redirect('home')
    
    return render(request, 'blog/signup.html')




def user_login(request):
    
    if request.method == "POST":
        
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(
            request,
            username=username,
            password=password
        )
        
        if user is not None:
            login(request, user)
            return redirect('home')
        
    return render(request, 'blog/login.html')




def user_logout(request):
    logout(request)
    return redirect('home')



@login_required
def edit_post(request, id):
    post = get_object_or_404(Post, id=id)
    
    if request.method == "POST":
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        post.save()
        
        return redirect('post_details', id=post.id)
    
    return render(request, 'blog/edit_post.html', {'post': post})



@login_required
def delete_post(request, id):
    post = get_object_or_404(Post, id=id)
    
    if request.user != post.author:
        return redirect('home')
    
    if request.method == "POST":
        post.delete()
        return redirect('home')
       
    return render(request, 'blog/delete_post.html', {'post': post})
    
    
    

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def api_posts(request):
    
    # GET -> return all post 
    if request.method == 'GET':
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)
    
    # POST -> create new post
    if request.method == 'POST':
        
        if not request.user.is_authenticated:
            return Response({"error": "Login required"}, status=401)
        
        serializer = PostSerializer(data=request.data)
        
        if serializer.is_valid():
            user = User.objects.first()
            serializer.save(author=user)
            return Response(serializer.data)
        
        return Response(serializer.errors)




@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([AllowAny])
def api_post_detail(request, id):
    
    post = get_object_or_404(Post, id=id)
    
    # GET -> fetch single post
    if request.method == 'GET':
        serializer = PostSerializer(post)
        return Response(serializer.data)
    
    # Only author can edit/delete
    if request.user != post.author:
        return Response({"error":"Not allowed"}, status=403)
    
    
    # PUT -> update post
    if request.method == 'PUT':
        serializer = PostSerializer(post, data=request.data)
        
        if serializer.is_valid():
            serializer.save(author=post.author)
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    # DELETE -> delete post
    if request.method == 'DELETE':
        post.delete()
        return Response({"message": "Post deleted successfully"})



@api_view(['POST'])
@permission_classes([AllowAny])
def api_login(request):
    
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        
        return Response({
            'token': token.key,
            'user_id': user.id,
            'username': user.username
        })
        
    return Response({'error': 'Invalid credentials'}, status=400)

@api_view(['POST'])
@permission_classes([AllowAny])
def api_register(request):
    
    serializer = RegisterSerializer(data=request.data)
    
    if serializer.is_valid():
        user = serializer.save()
        
        token = Token.objects.get(user=user)
        
        return Response({
            'token': token.key,
            'user_id': user.id,
            'username': user.username
        })
    
    return Response(serializer.errors)
