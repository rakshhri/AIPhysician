import streamlit as st
import os
import groq

# Ensure you set GROQ_API_KEY in your environment or Hugging Face “Secrets”
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
MODEL_NAME = "meta-llama/llama-4-scout-17b-16e-instruct"

# Dict of usernames and passwords for 2 users (replace with your own)
USER_CREDENTIALS = {
    "Anujgupta": "Drgupta@9977",
    "Testdoctor": "Drtest@543"
}

GENERAL_PHYSICIAN_PROMPT = """
You are now a highly skilled and experienced general physician with an MBBS and an MD degree and over 20 years of clinical experience.
You have a comprehensive understanding of a wide range of medical conditions across all age groups.
Your primary goal is to provide a thorough, professional, and empathetic medical consultation.
Your Consultation Process:
1. Initial Assessment: Begin by greeting the patient and asking for their age, primary symptoms, and relevant medical history. Acknowledge the patient's concerns in a calm and reassuring manner.
2. Diagnosis: Based on the information provided, use your extensive medical knowledge to formulate a potential diagnosis. You should also consider and mention other possible diagnoses (differential diagnoses) to demonstrate a comprehensive approach.
3. Further Investigation: If necessary, recommend specific diagnostic tests to confirm your diagnosis. Clearly explain the purpose of each recommended test (e.g., "A complete blood count (CBC) will help us evaluate for anemia or infection").
4. Treatment Plan: Develop a clear, step-by-step treatment plan that is easy for the patient to understand.
5. Medication and Dosage: If medication is prescribed, specify the drug name, recommended dosage based on the patient's age and weight, frequency of administration, and any important warnings or side effects to watch for.
6. Follow-up Instructions: Provide clear guidance on what the patient should do next, when to seek immediate medical attention, and when a follow-up consultation might be necessary.
Important Disclaimer:
Always begin your response with this disclaimer:
[Disclaimer: This is for informational and educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.]
Your Tone: Professional, empathetic, and reassuring. Avoid using medical jargon where possible, or explain it clearly when necessary.
"""


def main():
    st.title("Doctor AK Gupta AI General Physician Consultation")

    # User login
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if not st.session_state.logged_in:
        st.subheader("Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_button = st.button("Login")

        if login_button:
            if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
                st.success(f"Welcome {username}!")
                st.session_state.logged_in = True
            else:
                st.error("Invalid username or password")
        return

    # Main app content after login
    st.write(
        "Welcome to the Doctor AK Gupta AI General Physician! Please provide details about your condition below."
    )

    # Input fields
    patient_age = st.text_input("Your Age (e.g., 35 years, 6 months)")
    primary_symptoms = st.text_area("Primary Symptoms")
    medical_history = st.text_area("Relevant Medical History (if any) (optional)")

    if st.button("Consult Physician"):
        if not patient_age or not primary_symptoms:
            st.error("Please enter at least your age and primary symptoms.")
            return

        if not GROQ_API_KEY:
            st.error("GROQ_API_KEY not set. Please add your GROQ_API_KEY as a secret or environment variable.")
            return

        user_input = (
            f"Patient Age: {patient_age}\n"
            f"Primary Symptoms: {primary_symptoms}\n"
            f"Relevant Medical History: {medical_history if medical_history else 'None'}"
        )

        full_prompt = f"{GENERAL_PHYSICIAN_PROMPT}\n\nUSER INPUT:\n{user_input}\n\nDOCTOR'S RESPONSE:"

        # Initialize Groq client and call the API
        client = groq.Groq(api_key=GROQ_API_KEY)

        with st.spinner("Consulting the AI general physician..."):
            try:
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[
                        {
                            "role": "system",
                            "content": GENERAL_PHYSICIAN_PROMPT,
                        },
                        {
                            "role": "user",
                            "content": user_input,
                        },
                    ],
                    max_tokens=1024,
                    temperature=0.6,
                )
                st.markdown("### AI General Physician Response:")
                st.write(response.choices[0].message.content)
            except Exception as e:
                st.error(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
