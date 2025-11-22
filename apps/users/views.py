from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from apps.users import serializers, models
from apps.base.views import BaseGenericViewSet
from apps.authentication.serializers import PasswordSerializer


class UserViewSet(BaseGenericViewSet):
    model = models.User
    serializer_class = serializers.UserSerializer
    out_serializer_class = serializers.UserOutSerializer
    queryset = serializer_class.Meta.model.objects.filter(is_active=True)
    permission_types = {
        "list": ["admin"],
        "retrieve": ["admin"],
        "set_password": ["admin"],
        "create": ["admin"],
        "update": ["admin"],
    }

    def list(self, request):
        offset = int(self.request.query_params.get("offset", 0))
        limit = int(self.request.query_params.get("limit", 10))

        users = self.queryset.all()[offset : offset + limit]
        users_out_serializer = self.out_serializer_class(users, many=True)
        return Response(data=users_out_serializer.data, status=status.HTTP_200_OK)

    def create(self, request):
        user_serializer = self.serializer_class(data=request.data)
        if user_serializer.is_valid():
            user_serializer.save()
            user = self.get_object(user_serializer.data.get("id"))
            user_out_serializer = self.out_serializer_class(user)
            return Response(
                data=user_out_serializer.data, status=status.HTTP_201_CREATED
            )
        return Response(
            data=user_serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE
        )

    def retrieve(self, request, pk):
        user = self.get_object(pk)
        user_out_serializer = self.out_serializer_class(user)
        return Response(data=user_out_serializer.data, status=status.HTTP_200_OK)

    def update(self, request, pk):
        user = self.get_object(pk)
        user_out_serializer = self.out_serializer_class(
            user, data=request.data, partial=True
        )
        if user_out_serializer.is_valid():
            user_out_serializer.save()
            return Response(
                data=user_out_serializer.data, status=status.HTTP_202_ACCEPTED
            )
        return Response(
            data=user_out_serializer.errors, status=status.HTTP_400_BAD_REQUEST
        )

    @action(detail=True, methods=["post", "put"])
    def set_password(self, request, pk=None):
        current_user = self.request.user
        user = self.get_object(pk)
        password_serializer = PasswordSerializer(
            data=request.data, context={"current_user": current_user, "user": user}
        )
        if password_serializer.is_valid():
            user.set_password(password_serializer.validated_data["password"])
            user.save()
            return Response(
                data={"message": "Password updated"}, status=status.HTTP_200_OK
            )
        return Response(
            data=password_serializer.errors, status=status.HTTP_400_BAD_REQUEST
        )

    def destroy(self, request, pk):
        user = self.get_object(pk)
        record.status = "inactive"
        user.save()
        return Response(data={"message": "Deleted"}, status=status.HTTP_200_OK)