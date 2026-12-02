from django import forms

# (field name, label, example value from the dataset)
FIELDS = [
    ("RI", "Refractive index (RI)", 1.52101),
    ("Na", "Sodium (Na) %", 13.64),
    ("Mg", "Magnesium (Mg) %", 4.49),
    ("Al", "Aluminium (Al) %", 1.10),
    ("Si", "Silicon (Si) %", 71.78),
    ("K", "Potassium (K) %", 0.06),
    ("Ca", "Calcium (Ca) %", 8.75),
    ("Ba", "Barium (Ba) %", 0.0),
    ("Fe", "Iron (Fe) %", 0.0),
]


class GlassForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, label, _example in FIELDS:
            self.fields[name] = forms.FloatField(
                label=label,
                min_value=0,
                widget=forms.NumberInput(attrs={"step": "any"}),
            )
