raw_names = [
    "  aDA   obi ",
    "TUNDE BELLO",
    " fatima yusuf  ",
    "cHiDi    OKAFOR",
    "\tzainab ADE\n",
]

clean_names = [" ".join(name.strip().split()).title() for name in raw_names]

weights_kg = [1, 2.5, 5, 10, 25]
weights_lb = [round(kg * 2.20462, 2) for kg in weights_kg]

print("Cleaned names:", clean_names)
print("Weights in kg:", weights_kg)
print("Weights in lb:", weights_lb)

