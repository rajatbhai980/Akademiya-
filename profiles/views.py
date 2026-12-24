from django.shortcuts import render
from base.models import * 
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import * 
from django.db.models import Q

from rest_framework.pagination import PageNumberPagination

class ViewProfile(APIView): 
    def get(self, request, pk):
        scholar = Scholar.objects.get(pk=pk)
        performance = scholar.performance
        following_count = Follow.objects.filter(follower=scholar).count()
        follower_count =  Follow.objects.filter(followee=scholar).count()
        follow_set = Follow.objects.select_related('follower', 'followee').filter(Q(follower=scholar) | Q(followee=scholar))
        followers = []
        followees = []
        for follow_obj in follow_set: 
            if follow_obj.follower == scholar: 
                followees.append({'id': follow_obj.followee.id,'username' : follow_obj.followee.username})
            else: 
                followers.append({'id': follow_obj.follower.id,'username' : follow_obj.follower.username})
        data = {
            "profile_info": scholar, 
            "performance_info": performance, 
            "follower_count": follower_count, 
            "followee_count": following_count, 
            "followers": followers, 
            "followees": followees
        }
        serializer =FullProfileSerializer(data)
        return Response(serializer.data, status=status.HTTP_200_OK)

class UpdateProfile(APIView):
    """
    Update the authenticated user's profile information.

    Payload structure:
    {
        "username": "string",        // Optional: User's display name
        "photo": "file",             // Optional: Profile photo file
        "semester": "integer",       // Optional: Academic semester (1-8)
        "bio": "string"              // Optional: User biography/description
    }

    All fields are optional. Only provided fields will be updated.
    """
    def patch(self, request):
        scholar = Scholar.objects.get(pk=request.user.pk)

        serializer = UpdateProfileSerializer(scholar, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET'])
def search_profiles(request):
    query = request.GET.get('q', '')
    if query:
        paginator = PageNumberPagination()
        paginator.page_size = 2

        queryset = Scholar.objects.filter(
            Q(username__icontains=query) | Q(bio__icontains=query)
        ).order_by('id')
    else:
        queryset = Scholar.objects.none()

    paginated_queryset = paginator.paginate_queryset(queryset, request)
    serializer = SearchProfileSerializer(paginated_queryset, many=True)
    return paginator.get_paginated_response(serializer.data)
