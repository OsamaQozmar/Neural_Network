from django.shortcuts import get_object_or_404, redirect, render

from .ml.classifier import classify_image
from .models import Prediction


def upload_view(request):
    if request.method == "POST" and request.FILES.get("image"):
        prediction = Prediction.objects.create(
            image=request.FILES["image"],
            label="",
            confidence=0.0,
        )
        label, confidence = classify_image(prediction.image.path)
        prediction.label = label
        prediction.confidence = confidence
        prediction.save(update_fields=["label", "confidence"])
        return redirect("result", pk=prediction.pk)

    return render(request, "object_detection/upload.html")


def result_view(request, pk: int):
    prediction = get_object_or_404(Prediction, pk=pk)
    history = Prediction.objects.order_by("-created_at")[:10]
    return render(
        request,
        "object_detection/result.html",
        {"prediction": prediction, "history": history},
    )