import streamlit as st

st.set_page_config(
    page_title="Cervical Spine, Scapula & Shoulder",
    page_icon="🩺",
    layout="centered"
)

st.title("Cervical Spine, Scapula & Shoulder")
st.caption("Doctor Quick Reminder • Rule-based • No AI")

st.warning(
    "Concise clinical reminder only. Use clinical judgment and local referral guidelines."
)

tab1, tab2 = st.tabs(["🚩 Red Flags", "🧠 Differential Diagnoses"])

with tab1:

    st.subheader("Red Flags")

    st.markdown("""

### Trauma
- Suspected cervical fracture/dislocation
- Shoulder dislocation
- Clavicle or scapular fracture
- Unable to actively elevate arm

### Neurologic
- Progressive limb weakness
- Bilateral symptoms
- Hyperreflexia or gait disturbance
- New bowel/bladder dysfunction
- Myelopathic signs

### Infection
- Fever with severe neck pain
- Septic arthritis
- Osteomyelitis
- Epidural abscess

### Vascular / Referred
- Chest pain radiating to shoulder
- Acute upper limb ischemia

### Malignancy
- Persistent night pain
- Unexplained weight loss
- Enlarging mass

""")

with tab2:

    st.subheader("Differential Diagnoses")

    st.markdown("""

### Cervical Spine
- Cervical strain
- Cervical spondylosis
- Cervical radiculopathy
- Cervical myelopathy
- Facet joint pain

### Scapular Region
- Myofascial pain syndrome
- Rhomboid strain
- Levator scapulae strain
- Scapular dyskinesis
- Scapulothoracic bursitis

### Shoulder
- Rotator cuff tendinopathy
- Rotator cuff tear
- Shoulder impingement
- Adhesive capsulitis
- AC joint sprain
- Glenohumeral osteoarthritis
- Shoulder instability

### Others
- Fibromyalgia
- Referred cardiac pain
- Pancoast tumor

""")

st.divider()

st.caption("KU KPS Pain Consult • Doctor QR • No AI • No data collection")
