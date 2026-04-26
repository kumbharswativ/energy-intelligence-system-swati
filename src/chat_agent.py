def answer_question(question, combined_all_df, selected_region, selected_year):
    q = question.lower()

    if "highest" in q and "production" in q:
        year = selected_year
        for word in q.split():
            if word.isdigit() and len(word) == 4:
                year = int(word)

        year_df = combined_all_df[combined_all_df["Year"] == year]

        if year_df.empty:
            return f"No data available for {year}."

        top = year_df.sort_values("Production", ascending=False).iloc[0]

        return (
            f"**Data-backed answer:** In {year}, **{top['Region']}** has the highest "
            f"projected production at **{top['Production']:,.0f} MBBL**.\n\n"
            f"**Inference:** This region may be the strongest production opportunity for that year."
        )

    if "summarize" in q or "opportunity" in q:
        region_df = combined_all_df[
            (combined_all_df["Region"] == selected_region)
            & (combined_all_df["Year"] == selected_year)
        ]

        if region_df.empty:
            return "No matching data found."

        row = region_df.iloc[0]

        return (
            f"**Data-backed summary for {selected_region}:** Production in {selected_year} is "
            f"**{row['Production']:,.0f} MBBL** and the value is labeled as **{row['Type']}**.\n\n"
            f"**Inference:** This region should be evaluated based on both forecast direction and historical stability."
        )

    return (
        "I can answer questions like:\n\n"
        "- Which region has the highest projected production for 2027?\n"
        "- Summarize the opportunity for Texas.\n"
        "- What is the projected production for the selected region?"
    )