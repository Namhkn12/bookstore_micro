from rest_framework import serializers
from .models import Customer, Address, Job

class JobSerializer(serializers.ModelSerializer):

    class Meta:
        model = Job
        fields = "__all__"

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = "__all__"


class CustomerSerializer(serializers.ModelSerializer):
    addresses = AddressSerializer(many=True, read_only=True)
    job = JobSerializer(read_only=True)
    job_id = serializers.PrimaryKeyRelatedField(
        queryset=Job.objects.all(),
        source="job",
        write_only=True
    )
    class Meta:
        model = Customer
        fields = "__all__"