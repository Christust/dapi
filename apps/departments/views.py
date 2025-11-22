from rest_framework.response import Response
from rest_framework import status
from apps.base.views import BaseGenericViewSet
from . import models
from . import serializers

class DepartmentViewSet(BaseGenericViewSet):
    model = models.Department
    serializer_class = serializers.DepartmentSerializer
    out_serializer_class = serializers.DepartmentOutSerializer
    queryset = serializer_class.Meta.model.objects.filter(status="active")
    permission_types = {
        "list": ["admin"],
        "retrieve": ["all"],
        "set_password": ["all"],
        "create": ["all"],
        "update": ["all"],
    }

    def list(self, request):
        offset = int(self.request.query_params.get("offset", 0))
        limit = int(self.request.query_params.get("limit", 10))

        records = self.queryset.all()[offset : offset + limit]
        records_out_serializer = self.out_serializer_class(records, many=True)
        return Response(data=records_out_serializer.data, status=status.HTTP_200_OK)

    def create(self, request):
        current_user = self.request.user
        record_serializer = self.serializer_class(data=request.data, context={"current_user": current_user})
        if record_serializer.is_valid():
            from apps.base.helpers import console_log
            console_log("PASS")
            record_serializer.save()
            record = self.get_object(record_serializer.data.get("id"))
            record_out_serializer = self.out_serializer_class(record)
            return Response(
                data=record_out_serializer.data, status=status.HTTP_201_CREATED
            )
        return Response(
            data=record_serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE
        )

    def retrieve(self, request, pk):
        record = self.get_object(pk)
        record_out_serializer = self.out_serializer_class(record)
        return Response(data=record_out_serializer.data, status=status.HTTP_200_OK)

    def update(self, request, pk):
        record = self.get_object(pk)
        record_out_serializer = self.out_serializer_class(
            record, data=request.data, partial=True
        )
        if record_out_serializer.is_valid():
            record_out_serializer.save()
            return Response(
                data=record_out_serializer.data, status=status.HTTP_202_ACCEPTED
            )
        return Response(
            data=record_out_serializer.errors, status=status.HTTP_400_BAD_REQUEST
        )

    def destroy(self, request, pk):
        record = self.get_object(pk)
        record.status = "inactive"
        record.save()
        return Response(data={"message": "Deleted"}, status=status.HTTP_200_OK)