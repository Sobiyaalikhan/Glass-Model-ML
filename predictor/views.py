from django.shortcuts import render

from .forms import FIELDS, GlassForm
from .ml import predict_glass


def index(request):
    result = None
    ranked = None
    error = None

    if request.method == "POST":
        form = GlassForm(request.POST)
        if form.is_valid():
            try:
                result, ranked = predict_glass(form.cleaned_data)
            except FileNotFoundError:
                error = "Model file not found. Run 'python train_model.py' first."
    else:
        form = GlassForm()

    context = {
        "form": form,
        "result": result,
        "ranked": ranked,
        "error": error,
        "example": {name: example for name, _label, example in FIELDS},
    }
    return render(request, "predictor/index.html", context)
