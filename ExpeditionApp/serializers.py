from rest_framework import serializers
from .models import Expedition

class ExpeditionSerializer(serializers.ModelSerializer):   
    class Meta:
        model = Expedition
        fields = '__all__'                                  
        read_only_fields = ['reference', 'created_at', 'updated_at','entreprise']
    def validate_poids(self,value):
        if value <=0:
            raise serializers.ValidationError("le pods doit etre superieu a 0")
        return value 
    def validate_entreprise(self,value):
        if not value:
            raise serializers.ValidationError("une entreprise doit etre selectionnnée ")
        return value 