import streamlit as st
import numpy as np

st.title("📊 Mean, Variance & Standard Deviation Calculator")

user_input = st.text_input("Enter 9 numbers separated by commas (e.g. 10,1,2,3,4,5,6,7,8)")

if user_input:
    try:
        numbers = [float(i.strip()) for i in user_input.split(",")]

        if len(numbers) != 9:
            st.error("Please enter exactly 9 numbers.")
        else:
            mean = np.mean(numbers)
            variance = np.var(numbers)
            std_dev = np.std(numbers)

            result = {
                "Mean": round(mean, 2),
                "Variance": round(variance, 2),
                "Standard Deviation": round(std_dev, 2)
            }

            st.success("Calculation successful! ✅")
            st.json(result)

    except ValueError:
        st.error("Invalid input. Make sure all values are numeric and separated by commas.")
    except Exception as e:
        st.error(f"Unexpected error: {str(e)}")
