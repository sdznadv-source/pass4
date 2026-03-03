import streamlit as st
import pandas as pd

# הגדרות עיצוב בסיסיות
st.set_page_config(page_title="איתור פרטי גישה", layout="centered")

# --- שכבת אבטחה ---
# שים כאן סיסמה כללית שרק המשתמשים שלך ידעו כדי להיכנס לאתר
SITE_PASSWORD = "1234" 

if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    st.title("כניסה למערכת")
    pwd_input = st.text_input("הזן סיסמת גישה לאתר:", type="password")
    if st.button("כניסה"):
        if pwd_input == SITE_PASSWORD:
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.error("סיסמה שגויה")
    st.stop()
# ------------------

st.title("🔍 מערכת אחזור פרטים")
st.write("הזינו מספר תעודת זהות כדי לקבל את פרטי המשתמש שלכם.")

# טעינת הנתונים
@st.cache_data
def load_data():
    # קריאת הקובץ - חשוב לוודא ש-pass.csv נמצא באותה תיקייה
    return pd.read_csv('pass.csv', dtype={'id': str})

try:
    df = load_data()

    # שדה קלט לחיפוש
    search_id = st.text_input("הקלידו מספר תעודת זהות:")

    if search_id:
        # חיפוש בשורות לפי עמודת id
        result = df[df['id'] == search_id.strip()]
        
        if not result.empty:
            user_info = result.iloc[0]
            st.success(f"שלום {user_info['name']}!")
            
            # הצגת הפרטים בתוך תיבות מעוצבות
            col1, col2 = st.columns(2)
            with col1:
                st.metric("קוד משתמש", user_info['user'])
            with col2:
                st.metric("סיסמה", user_info['password'])
        else:
            st.error("תעודת הזהות לא נמצאה במערכת.")

except Exception as e:
    st.error(f"שגיאה בטעינת הנתונים: {e}")

st.caption("מערכת פנימית - נא לשמור על סודיות הפרטים")