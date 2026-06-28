
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [

path('login/',views.login),
path('login_post/',views.login_post),
path('changepw/',views.changepw),
path('changepw_post/',views.changepw_post),
path('forgotpw/',views.forgotpw),
path('forgotpw_post/',views.forgotpw_post),
path('viewuserdetails/',views.viewuserdetails),
path('viewuserdetails_post/',views.viewuserdetails_post),
path('viewcomplaints/',views.viewcomplaints),
path('viewcomplaints_post/',views.viewcomplaints_post),
path('sendreply/<cid>',views.sendreply),
path('sendreply_post/',views.sendreply_post),
path('viewreview/',views.viewreview),
path('viewreview_post/',views.viewreview_post),
path('home/',views.home),

path('user_signup/',views.user_signup),
path('viewprofile/',views.viewprofile),
path('editprofile/',views.editprofile),
path('viewotherusers/',views.viewotherusers),
path('sendfriendrequest/',views.sendfriendrequest),
path('addpost/',views.addpost),
path('viewcomments/',views.viewcomments),
path('viewrequeststatus/',views.viewrequeststatus),
path('viewfriendrequest/',views.viewfriendrequest),
path('viewfriendsprofile/',views.viewfriendsprofile),
path('viewfriendspost/',views.viewfriendspost),
path('sendcomplaints/',views.sendcomplaints),
path('viewreply/',views.viewreply),
path('viewpostnotifications/',views.viewpostnotifications),
path('sendappreview/',views.sendappreview),
path('changepassword/',views.changepassword),
path('viewmyposts/',views.viewmyposts),
path('userlogin/',views.userlogin),
path('acceptrequest/',views.acceptrequest),
path('rejectrequest/',views.rejectrequest),

]
