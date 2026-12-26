from django.shortcuts import render, redirect

from ..models import Prediction
from ..ml import classify_image

def upload_view(request):
    if request.method == "POST" and request.FILES.get("image"):
        image = request.FILES["image"]

        prediction = Prediction.objects.create(
            image=image
        )
        label, confidence = classify_image(prediction.image.path)
        prediction.label = label
        prediction.confidence = confidence
        prediction.save()

        return redirect("result", pk=prediction.pk)
    return render(request, "object_detection/upload.html")
