import pandas as pd
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.parsers import MultiPartParser, FormParser

from .models import SourceFile, StagingRecord
from .serializers import ExcelUploadSerializer


class ExcelUploadView(GenericAPIView):
    serializer_class = ExcelUploadSerializer
    permission_classes = [AllowAny]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        file = serializer.validated_data['file']

        source_file = SourceFile.objects.create(
            file_name=file.name,
            uploaded_by=request.user if request.user.is_authenticated else None
        )

        ingest_excel(source_file.id) 
        return Response(
                {"message": "File uploaded successfully"},
                status=status.HTTP_201_CREATED
            )

