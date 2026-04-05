import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("🌐 Network Tool")

# Added key to avoid ID conflict
network = st.text_input("Network Address", "192.168.10.0", key="network_input")
cidr = st.number_input("CIDR", 0, 32, 26, key="cidr_input")

if st.button("Calculate", key="calculate_button"):
    response = requests.get(
        f"{API_URL}/network-info",
        params={"network": network, "cidr": cidr}
    )

    if response.status_code == 200:
        data = response.json()

        st.subheader("Network Information")
        st.write("🌐 Network:", data["network"])
        st.write("📢 Broadcast:", data["broadcast"])
        st.write("🧮 Netmask:", data["netmask"])
        st.write("💻 Total hosts:", data["total_hosts"])
        st.write("🚪 Gateway:", data["gateway"])

        st.subheader("📋 Hosts")
        st.text_area("Hosts", "\n".join(data["hosts"]), height=300)
    else:
        st.error(f"API Error ❌ code: {response.status_code}")
        st.write(response.text)