import streamlit as st
import logic  

st.set_page_config(page_title="Sistem Kasir Digital", page_icon="🛒")
st.title("🎫 Generator Struk Pembelian")

if 'keranjang' not in st.session_state:
    st.session_state.keranjang = []

with st.form("input_barang"):
    col1, col2, col3 = st.columns([3, 2, 2])
    
    with col1:
        nama_barang = st.text_input("Nama Barang")
    with col2:
        harga = st.number_input("Harga Satuan", min_value=0, step=500)
    with col3:
        jumlah = st.number_input("Jumlah", min_value=1, step=1)
    
    submit_button = st.form_submit_button("Tambah ke Keranjang")

    if submit_button and nama_barang:
       
        subtotal = harga * jumlah
        
        st.session_state.keranjang.append({
            "nama": nama_barang,
            "harga": harga,
            "jumlah": jumlah,
            "subtotal": subtotal
        })
        st.success(f"{nama_barang} ditambahkan!")


if st.session_state.keranjang:
    st.divider()
    st.subheader("Detail Pembelian")
    
    for index, item in enumerate(st.session_state.keranjang):
        st.write(f"{index+1}. {item['nama']} - {item['jumlah']} pcs x Rp{item['harga']:,} = **Rp{item['subtotal']:,}**")

    total_kotor = logic.hitung_total(st.session_state.keranjang)
    potongan = logic.hitung_diskon(total_kotor)
    total_akhir = total_kotor - potongan

    st.info(f"Total Belanja: Rp{total_kotor:,}")
    if potongan > 0:
        st.warning(f"Diskon Didapat: - Rp{potongan:,}")
    
    st.markdown(f"### Total Bayar: **Rp{total_akhir:,}**")

    if st.button("Reset Transaksi"):
        st.session_state.keranjang = []
        st.rerun()
else:
    st.write("Keranjang masih kosong.")