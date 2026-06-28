import datetime

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect

# Create your views here.
from myapp.models import *


def login(request):
    return render(request, 'loginindex.html')

def login_post(request):
    username=request.POST['textfield']
    password=request.POST['textfield2']
    re=Login.objects.filter(username=username,password=password)
    if re.exists():
        ree=Login.objects.get(username=username,password=password)
        request.session['lid']=ree.id
        if ree.type == "admin":
            return HttpResponse('''<script>alert("Login Successfull!");window.location='/myapp/home/'</script>''')
        else:
            return HttpResponse('''<script>alert("Invalid User!!!");window.location='/myapp/login/'</script>''')
    else:
        return HttpResponse('''<script>alert("Invalid Username or Password!!");window.location='/myapp/login/'</script>''')

def forgotpw(request):
    return render(request, 'forgot password.html')

def forgotpw_post(request):
    username = request.POST['textfield']
    return HttpResponse("success")


def home(request):
    return render(request,'homeindex.html')


def changepw(request):
    return render(request, 'change password.html')

def changepw_post(request):
    currentpassword = request.POST['textfield']
    newpassword = request.POST['textfield2']
    confirmpassword = request.POST['textfield3']
    pa=Login.objects.filter(id=request.session['lid'],password=currentpassword)
    if pa.exists():
        if newpassword==confirmpassword:
            pa = Login.objects.filter(id=request.session['lid'], password=currentpassword).update(password=confirmpassword)
            return HttpResponse('''<script>alert("Password Updated Successfully!!!!");window.location='/myapp/login/'</script>''')
        else:
            return HttpResponse('''<script>alert("Invalid Password!!");window.location='/myapp/changepw/'</script>''')
    else:
        return HttpResponse('''<script>alert("User not Found");window.location='/myapp/changepw/'</script>''')

def viewuserdetails(request):
    vi=User.objects.all()
    return render(request, 'View user details.html',{"data":vi})

def viewuserdetails_post(request):
    search=request.POST['textfield']
    vi = User.objects.filter(username__icontains=search)
    return render(request, 'View user details.html', {"data": vi})


def viewcomplaints(request):
    cc = Complaints.objects.all()
    return render(request, 'view complaint.html',{"data":cc})

def viewcomplaints_post(request):
    fromdate=request.POST['textfield']
    todate=request.POST['textfield2']
    cc = Complaints.objects.filter(date__range=[fromdate,todate])
    return render(request, 'view complaint.html', {"data": cc})


def sendreply(request,cid):
    return render(request, 'send reply.html',{"cid":cid})
def sendreply_post(request):
    reply=request.POST['textfield']
    cid=request.POST['cid']
    res=Complaints.objects.filter(id=cid).update(reply=reply,status="replied")
    return redirect('/myapp/viewcomplaints/')
def viewreview(request):
    rr = Review.objects.all()
    return render(request, 'view review.html',{"data": rr})
def viewreview_post(request):
    fromdate = request.POST['textfield']
    todate = request.POST['textfield2']
    rr = Review.objects.filter(date__range=[fromdate, todate])
    return render(request, 'view review.html',{"data":rr})



# -------------------------user----------------------


def user_signup(request):
    username=request.POST['username']
    name=request.POST['name']
    photo = request.POST['photo']
    from datetime import datetime
    date=datetime.now().strftime("%Y%m%d%H%M%S")
    import base64
    a=base64.b64decode(photo)
    fh=open("C:\\Users\\afzal\\PycharmProjects\\cyberbullyingdetection\\media\\"+date+".jpg","wb")
    path="/media/"+date+".jpg"
    fh.write(a)
    fh.close()
    email=request.POST['email']
    phone = request.POST['phone']
    dob = request.POST['dob']
    gender = request.POST['gender']
    place = request.POST['place']
    bio= request.POST['bio']
    password = request.POST['password']
    confirmpass= request.POST['confirmpass']

    print(User,'============'+username)


    # if password == confirmpass:
    l=Login()
    l.username=email
    l.password = confirmpass
    l.type= 'user'
    l.save()

    u=User()
    u.photo=path
    u.username=username
    u.name=name
    u.email=email
    u.gender=gender
    u.dob=dob
    u.phone=phone
    u.place=place
    u.bio=bio
    u.LOGIN_id=l.id
    u.save()
    return JsonResponse({'status':"ok"})
    # else:
    #     return JsonResponse({'status':"no"})


def userlogin(request):
    username = request.POST['textfield']
    password = request.POST['password']
    ren = Login.objects.filter(username=username, password=password)
    if ren.exists():
        reen = Login.objects.get(username=username, password=password)
        if reen.type == "user":
            return JsonResponse({'status': "ok",'lid':str(reen.id)})
        else:
            return JsonResponse({'status': "no"})
    else:
        return JsonResponse({'status': "no"})

def viewprofile(request):
    lid = request.POST['lid']
    res=User.objects.get(LOGIN_id=lid)
    return JsonResponse({'status':"ok",
                         'photo':res.photo,
                         'name':res.username,
                         'bio':res.bio,
                         'email':res.email,
                         'phone':res.phone,
                         'gender':res.gender,
                         'dob':res.dob,
                         'place':res.place})

def editprofile(request):
    lid=request.POST['lid']
    username = request.POST['username']
    # name = request.POST['name']
    photo = request.POST['photo']

    email = request.POST['email']
    phone = request.POST['phone']
    dob = request.POST['dob']
    gender = request.POST['gender']
    place = request.POST['place']
    bio = request.POST['bio']

    v = User.objects.get(LOGIN_id=lid)
    if len(photo)>1:
        from datetime import datetime
        date = datetime.now().strftime("%Y%m%d-%H%M%S")
        import base64
        a = base64.b64decode(photo)
        fh = open("C:\\Users\\afzal\\PycharmProjects\\cyberbullyingdetection\\media\\" + date + ".jpg", "wb")
        path = "/media/" + date + ".jpg"
        fh.write(a)
        fh.close()
        v.photo = path

    v.username = username
    # v.name = name
    v.email = email
    v.gender = gender
    v.dob = dob
    v.phone = phone
    v.place = place
    v.bio = bio
    v.save()

    return JsonResponse({'status':"ok"})
def viewotherusers(request):
    lid=request.POST['lid']
    res=User.objects.exclude(LOGIN_id=lid)
    l=[]
    for i in res:
        l.append({
            'id':i.id,
            'username':i.username,

            'photo':i.photo,
            'bio':i.bio,
            'login_id':i.LOGIN.id


        })
    return JsonResponse({'status':"ok",'data':l})

def sendfriendrequest(request):
    lid = request.POST['lid']
    uid = request.POST['uid']

    if Request.objects.filter(TO_id=uid).exists():
        return JsonResponse({'status': "no"})

    f=Request()
    f.FROM=User.objects.get(LOGIN_id=lid)
    f.TO=User.objects.get(id=uid)
    f.time=datetime.datetime.now().today().time()
    f.date=datetime.datetime.now().today().date()
    f.status='request'
    f.save()
    return JsonResponse({'status':"ok"})

def addpost(request):
    lid=request.POST['lid']
    photo=request.POST['photo']
    video=request.POST['video']
    caption=request.POST['caption']
    location=request.POST['location']
    from datetime import datetime
    date = datetime.now().strftime("%Y%m%d-%H%M%S")

    import base64
    a = base64.b64decode(photo)
    fh = open("C:\\Users\\afzal\\PycharmProjects\\cyberbullyingdetection\\media\\post\\" + date + ".jpg", "wb")
    path = "/media/post/" + date + ".jpg"
    fh.write(a)
    fh.close()

    p=Post()
    p.USER=User.objects.get(LOGIN_id=lid)
    p.photo=path
    p.video=video
    p.date=datetime.now().today()

    p.caption=caption
    p.location=location
    p.save()
    return JsonResponse({'status':"ok"})

def viewcomments(request):
    pid=request.POST['pid']
    com=Comments.objects.filter(POST_id=pid)
    l=[]
    for i in com:
        l.append({'id':i.id,'time':i.time,'date':i.date,'comments':i.comments,'USER':i.USER.name})
    return JsonResponse({'status':"ok",'data':l})

def viewrequeststatus(request):
    lid=request.POST['lid']
    print(lid)
    sta=Request.objects.filter(TO__LOGIN_id=lid,status="accepted")
    l=[]
    for i in sta:
        l.append({'id':i.id,
                  'name':i.FROM.username,
                  'time':i.time,
                  'status':i.status,
                  'date':i.date})
        print(l)
    return JsonResponse({'status':"ok",'data':l})

def viewfriendrequest(request):
    lid = request.POST['lid']
    req = Request.objects.filter(FROM__LOGIN_id=lid)
    l = []
    for i in req:
        l.append({'id': i.id,
                  'name': i.TO.username,
                  'photo': i.TO.photo,
                  'time': i.time,
                  'status': i.status,
                  'date': i.date})
    return JsonResponse({'statuss': "ok", 'data': l})

def viewfriendsprofile(request):
    lid=request.POST['lid']
    fpro=Request.objects.filter(FROM__LOGIN_id=lid,status='approved')
    l=[]
    for i in fpro:
        l.append({'id': i.id,
                  'name': i.TO.username,
                  'photo':i.TO.photo,
                  'bio': i.TO.bio,
                  'login_id':i.TO.LOGIN_id
                  })
    return JsonResponse({'status': "ok", 'data': l})

def viewfriendspost(request):

    pos=Post.objects.filter()
    l=[]
    for i in pos:
        l.append({
            'id':i.id,
            'USER':i.USER.username,
            'photo':i.photo,
            'video':i.video,
            'date':i.date,'caption':i.caption,'location':i.location})
    return JsonResponse({'status':"ok",'data':l})

def sendcomplaints(request):
    lid=request.POST['lid']
    complaint=request.POST['complaint']
    a=Complaints()
    a.complaints=complaint
    a.date=datetime.datetime.now().date().today()
    a.reply='pending'
    a.status='pending'
    a.USER=User.objects.get(LOGIN_id=lid)
    a.save()

    return JsonResponse({'status':"ok"})

def viewreply(request):
    lid=request.POST['lid']
    rep = Complaints.objects.filter(USER__LOGIN_id=lid)
    l = []
    for i in rep:
        l.append({'id': i.id,
                  'complaints': i.complaints,
                  'date': i.date,
                  'reply': i.reply,
                  'status': i.status})
    return JsonResponse({'status':"ok",'data':l})

def viewpostnotifications(request):
    noti=Notifications.objects.filter()
    l=[]
    for i in noti:
        l.append({'id':i.id,
                  'POST':i.POST,
                  'time':i.time,
                  'date':i.date,
                  'status':i.status,
                  'name':i.POST.USER.username,
                  'notification':i.notification})

    return JsonResponse({'status':"ok",'data':l})

def sendappreview(request):
    lid = request.POST['lid']
    review = request.POST['review']
    rating = request.POST['rating']
    a = Review()
    a.review = review
    a.date = datetime.datetime.now().date().today()
    a.rating=rating
    a.USER = User.objects.get(LOGIN_id=lid)
    a.save()

    return JsonResponse({'status': "ok"})

def viewappreview(request):
    vapp = Review.objects.filter()
    l = []
    for i in vapp:
        l.append({'id': i.id,
                  'USER': i.USER,
                  'date': i.date,
                  'review': i.review})
    return JsonResponse({'status': "ok", 'data': l})


def changepassword(request):
    lid=request.POST['lid']
    currentpassword=request.POST['currentpassword']
    newpassword=request.POST['newpassword']
    confirmpassword=request.POST['confirmpassword']
    pas = Login.objects.filter(id=lid, password=currentpassword)
    if pas.exists():
        if newpassword == confirmpassword:
            pass1 = Login.objects.filter( password=currentpassword,id=lid).update(password=confirmpassword)

            return JsonResponse({'status': "ok"})

        else:
            return JsonResponse({'status': "no"})
    else:
        return JsonResponse({'status':"no"})

def viewmyposts(request):
    lid=request.POST['lid']
    mypos = Post.objects.filter(USER__LOGIN_id=lid)
    l = []
    for i in mypos:
        l.append({
            'id': i.id,
            'USER': i.USER.username,
            'photo': i.photo,
            'video': i.video,
            'date': i.date,
            'caption': i.caption,
            'location': i.location
        })
    return JsonResponse({'status': "ok", 'data': l})



def acceptrequest(request):
    tid = request.POST['uid']
    a = Request.objects.filter(id=tid).update(status='accepted')
    return JsonResponse({'status': "ok"})

def rejectrequest(request):
    tid = request.POST['uid']
    a = Request.objects.filter(id=tid).update(status='rejected')
    return JsonResponse({'status': "ok"})


