from django.db import models


class Prediction(models.Model):
    image = models.ImageField(upload_to="uploads/")
    label = models.CharField(max_length=20)
    confidence = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def confidence_percent(self) -> int:
        return round(self.confidence * 100)