
import streamlit as st
from config import client, MODEL

st.set_page_config(
    page_title="FlipIQ",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 FlipIQ")
st.subheader("AI-Powered Real Estate Investment Analyst")

st.write(
    "Evaluate residential properties for potential "
    "fix-and-flip investments."
)

st.divider()

with st.form("property_form"):

    st.subheader("Property Information")

    address = st.text_input(
        "Property Address",
        placeholder="123 Main Street, Baltimore, MD"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        purchase_price = st.number_input(
            "Asking Price ($)",
            min_value=0,
            value=250000,
            step=5000
        )

    with col2:
        square_feet = st.number_input(
            "Square Footage",
            min_value=0,
            value=1800
        )

    with col3:
        bedrooms = st.number_input(
            "Bedrooms",
            min_value=0,
            value=3
        )

    col4, col5 = st.columns(2)

    with col4:
        bathrooms = st.number_input(
            "Bathrooms",
            min_value=0.0,
            value=2.0,
            step=0.5
        )

    with col5:
        year_built = st.number_input(
            "Year Built",
            min_value=1800,
            max_value=2026,
            value=1950
        )

    condition = st.selectbox(
        "Current Property Condition",
        [
            "Unknown",
            "Cosmetic repairs needed",
            "Moderate renovation",
            "Major renovation",
            "Severe distress"
        ]
    )

    additional_notes = st.text_area(
        "Additional Information",
        placeholder="Describe known property issues, listing details, etc."
    )

    submitted = st.form_submit_button(
        "Analyze Property",
        type="primary"
    )


if submitted:

    if not address.strip():
        st.error("Please enter a property address.")

    else:

        property_details = f"""
        Address: {address}
        Asking Price: ${purchase_price:,.0f}
        Square Footage: {square_feet}
        Bedrooms: {bedrooms}
        Bathrooms: {bathrooms}
        Year Built: {year_built}
        Condition: {condition}
        Additional Notes: {additional_notes}
        """

        prompt = f"""
        You are a professional real estate investment analyst
        specializing in residential fix-and-flip investments.

        Review the following property information:

        {property_details}

        Provide:
        1. Initial property assessment.
        2. Potential investment opportunities.
        3. Missing information needed for underwriting.
        4. Major risks to investigate.
        5. Recommended next research steps.

        IMPORTANT:
        Do not invent comparable sales, market values,
        renovation costs, or financial facts.

        Clearly distinguish known information from
        assumptions and unknown information.

        This is a preliminary assessment, not an
        investment recommendation.
        """

        with st.spinner("Analyzing property..."):

            try:
                response = client.responses.create(
                    model=MODEL,
                    input=prompt
                )

                st.subheader("Initial Property Assessment")
                st.markdown(response.output_text)

            except Exception as e:
                st.error(f"API request failed: {e}")
