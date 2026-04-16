from django.shortcuts import render ,redirect
from django.views.generic import View
from Course_details.forms import *
from Course_details.models import*
from django.contrib.auth import authenticate , login , logout
from django.contrib import messages


class RegisterView(View):

    def get(self,request):

        form = RegisterForm()

        return render (request,'register.html',{'form':form})
    
    def post(self,request):

        form = RegisterForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data.get('email')

            password = form.cleaned_data.get('password')

            if User.objects.filter(username=email).exists():
                
                messages.error(request,"Email already exists")

                return redirect('register')
            
            User.objects.create_user(
                username=email,
                email=email,
                password=password
            )

            return redirect('login')
        
        return render(request,'register.html',{'form':form})

        
class LoginView(View):

    def get(self,request):

        form = LoginForm()

        return render(request,"login.html",{'form':form})
    
    def post(self,request):

        form = LoginForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data.get('email')

            password = form.cleaned_data.get('password')

            staf_login = authenticate(request,username=email,password=password)

            if staf_login:

                login(request, staf_login)

                return redirect('read_courses')

            
            else :

                form = LoginForm()

                messages.error(request, "Invalid email or password")

                return render(request,'login.html',{'form':form})
            
        return render(request,'login.html',{'form':form})
    

class LogoutView(View):

    def get(self,request):

        logout(request)

        return redirect("login")

            

class CourseView(View):

    def get(self,request):

        form = CourseForm()

        return render(request,"course.html",{'form':form})
    
    def post(self,request):

        form = CourseForm(request.POST)

        if form.is_valid():

            Courses.objects.create(**form.cleaned_data)

            # print("✅ Saved Successfully!")
        else:
           
        #    print("❌ Form Errors:", form.errors) 

           pass
        
        form = CourseForm()

        return render(request,'course.html',{'form':form})
    
class Course_readView(View):

    def get(self, request):
        
        courses = Courses.objects.all()
        departments = Department.objects.all()

        search_query = request.GET.get('search', '')
        department_filter = request.GET.get('department', '')

        if search_query:
            courses = courses.filter(course_name__icontains=search_query)
        
        if department_filter:
            courses = courses.filter(department__id=department_filter)

        data = request.user

        original_price = 0

        discount_price = 0

        course_data = []

        for i in courses:
        
            original_price = i.fees + i.miseellaneus_charge

            if original_price > 0 and i.Discount_fee:

                discount_price = original_price - round((original_price * i.Discount_fee.dicount / 100))

            else:

                discount_price = original_price

            course_data.append({
                'course': i,
                'original_price': original_price,
                'discount_price': discount_price
            })

        return render(request, 'read.html', {
            'course_data': course_data,
            'departments': departments,
            'search_query': search_query,
            'department_filter': department_filter,
            'data': data,
        }) 
    
class Course_specific(View):

    def get(self,request,**kwargs):

        id = kwargs.get('pk')
        
        course = Courses.objects.get(id=id)

        data = request.user

        total_fees = course.fees+ course.miseellaneus_charge

        discount_percent = 0

        discount_price = total_fees

        if course.Discount_fee and total_fees > 0:

            discount_percent = course.Discount_fee.dicount

            discount_price = round(total_fees - (total_fees * course.Discount_fee.dicount / 100))

        return render(request,'specific.html',{'course':course,'data':data,'discount_percent':discount_percent, 'discount_price':discount_price,'total_fees':total_fees})
    
class nav(View):
    
    def get(self,request):

        data = request.user

        return render(request,"nav.html",{'data':data})
    


class CertificateView(View):

    def get(self,request):

        Cert = Certificate.objects.all()

        data = request.user

        return render(request,"certificate.html",{'certificate':Cert,'data':data})