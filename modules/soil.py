def soil_advice(n, p, k, ph):
    tips = []

    if ph < 6:
        tips.append("Soil acidic hai, lime add karo.")
    elif ph > 8:
        tips.append("Soil alkaline hai, gypsum add karo.")
    else:
        tips.append("pH normal range me hai.")

    if n < 50:
        tips.append("Nitrogen kam hai, urea ya compost add karo.")

    if p < 30:
        tips.append("Phosphorus kam hai, DAP add karo.")

    if k < 40:
        tips.append("Potassium kam hai, MOP ya organic manure add karo.")

    return tips