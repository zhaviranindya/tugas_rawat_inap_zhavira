from flask import Flask, request, render_template, redirect, url_for, session, send_file
import mysql.connector
from fpdf import FPDF
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'zhavira np'

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'db_transaksirawatinap_zhavira'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/')
def home():
    return redirect(url_for('login_rawat'))

@app.route('/login', methods=['GET', 'POST'])
def login_rawat():
    error = ''
    if request.method == 'POST':
        username_zhavira = request.form.get('username_zhavira')
        password_zhavira = request.form.get('password_zhavira')
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM tb_user_zhavira WHERE username_zhavira=%s AND password_zhavira=%s",
                (username_zhavira, password_zhavira)
            )
            user = cursor.fetchone()
            cursor.close()
            conn.close()
            if user :
                session['loginzhavira'] = True
                session['username_zhavira'] = user['username_zhavira']
                session['password_zhavira'] = user['password_zhavira']

                return redirect(url_for('dashboard'))
            else :
                return render_template('login_rawat.html', error="Username atau Password Salah")
        except Exception as e:
            return f"Gagal koneksi ke database: {e}"
    return render_template('login_rawat.html')

@app.route('/dashboard')
def dashboard():
    if 'loginzhavira' not in session:
        return redirect(url_for('login_pengguna'))

    return render_template('dashboard_rawat.html')

@app.route('/transaksi')
def transaksi():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tb_transaksi_zhavira")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('transaksi_rawat.html', transaksi=result)
    except Exception as e:
        return f"Gagal koneksi ke database: {e}"

@app.route('/tambahtransaksi', methods=['GET', 'POST'])
def tambahtransaksi():

    if request.method == 'POST':
        id_rawat_zhavira = request.form.get('id_rawat_zhavira')
        id_pasien_zhavira = request.form.get('id_pasien_zhavira')
        nama_pasien_zhavira = request.form.get('nama_pasien_zhavira')
        id_kamar_zhavira = request.form.get('id_kamar_zhavira')
        harga_zhavira = request.form.get('harga_zhavira')
        tgl_masuk_zhavira = request.form.get('tgl_masuk_zhavira')
        tgl_keluar_zhavira = request.form.get('tgl_keluar_zhavira')
        total_biaya_zhavira = request.form.get('total_biaya_zhavira')
        status_pembayaran_zhavira = request.form.get('status_pembayaran_zhavira')
        tgl_zhavira = request.form.get('tgl_zhavira')
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT id_transaksi_zhavira FROM tb_transaksi_zhavira ORDER BY id_transaksi_zhavira DESC LIMIT 1
            """)

            last_id = cursor.fetchone()

            if last_id is None :
                id_transaksi_zhavira = "TX01"
            else :
                last_number = int(last_id[0][2:])
                new_number = last_number + 1
                id_transaksi_zhavira = f"TX{new_number:02d}"

            cursor.execute("""
                INSERT INTO tb_transaksi_zhavira (id_transaksi_zhavira, id_rawat_zhavira, id_pasien_zhavira, nama_pasien_zhavira, id_kamar_zhavira, harga_zhavira, tgl_masuk_zhavira, tgl_keluar_zhavira, total_biaya_zhavira, status_pembayaran_zhavira, tgl_zhavira)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (id_transaksi_zhavira, id_rawat_zhavira, id_pasien_zhavira, nama_pasien_zhavira, id_kamar_zhavira, harga_zhavira, tgl_masuk_zhavira, tgl_keluar_zhavira, total_biaya_zhavira, status_pembayaran_zhavira, tgl_zhavira))
            conn.commit()
            cursor.close()
            conn.close()
            return redirect(url_for('transaksi'))
        except Exception as e:
            return f"Gagal menambah data: {e}"
    return render_template('tambahtransaksi_rawat.html')

@app.route('/edittransaksi/<id_transaksi_zhavira>', methods=['GET', 'POST'])
def edit_transaksi(id_transaksi_zhavira):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tb_transaksi_zhavira WHERE id_transaksi_zhavira = %s", (id_transaksi_zhavira,))
    transaksi = cursor.fetchone()

    if not transaksi:
        cursor.close()
        conn.close()
        return f"Data dengan id transaksi id {id_transaksi_zhavira} tidak ditemukan."

    if request.method == 'POST':
        id_rawat_zhavira = request.form.get('id_rawat_zhavira')
        id_pasien_zhavira = request.form.get('id_pasien_zhavira')
        nama_pasien_zhavira = request.form.get('nama_pasien_zhavira')
        id_kamar_zhavira = request.form.get('id_kamar_zhavira')
        harga_zhavira = request.form.get('harga_zhavira')
        tgl_masuk_zhavira = request.form.get('tgl_masuk_zhavira')
        tgl_keluar_zhavira = request.form.get('tgl_keluar_zhavira')
        total_biaya_zhavira = request.form.get('total_biaya_zhavira')
        status_pembayaran_zhavira = request.form.get('status_pembayaran_zhavira')
        tgl_zhavira = request.form.get('tgl_zhavira')

        update_query = """
            UPDATE tb_transaksi_zhavira
            SET id_rawat_zhavira=%s, id_pasien_zhavira=%s, nama_pasien_zhavira=%s, id_kamar_zhavira=%s, harga_zhavira=%s, tgl_masuk_zhavira=%s, tgl_keluar_zhavira=%s, total_biaya_zhavira=%s, status_pembayaran_zhavira=%s, tgl_zhavira=%s
            WHERE id_transaksi_zhavira=%s
        """
        cursor.execute(update_query, (id_rawat_zhavira, id_pasien_zhavira, nama_pasien_zhavira, id_kamar_zhavira, harga_zhavira, tgl_masuk_zhavira, tgl_keluar_zhavira, total_biaya_zhavira, status_pembayaran_zhavira, tgl_zhavira, id_transaksi_zhavira))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('transaksi'))

    cursor.close()
    conn.close()
    return render_template('edithapus_transaksi_rawat.html', transaksi=transaksi)

@app.route('/hapustransaksi/<id_transaksi_zhavira>')
def hapus_transaksi(id_transaksi_zhavira):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tb_transaksi_zhavira WHERE id_transaksi_zhavira = %s", (id_transaksi_zhavira,))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('transaksi'))
    except Exception as e:
        return f"Gagal menghapus data: {e}"

@app.route('/pasien')
def pasien():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tb_pasien_zhavira")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('pasien_rawat.html', pasien=result)
    except Exception as e:
        return f"Gagal koneksi ke database: {e}"

@app.route("/cetak_pasien")
def cetak_pasien():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT id_pasien_zhavira, nama_zhavira FROM tb_pasien_zhavira')
    pasien = cursor.fetchall()

    class PDF(FPDF):
        def header(self):
            self.set_font('DejaVu', '', 16)
            self.set_text_color(30, 64, 175)
            self.cell(0, 10, "Laporan Data Pasien", ln=True, align='C')
            self.ln(2)
            self.set_draw_color(30, 64, 175)
            self.set_line_width(1)
            self.line(10, self.get_y(), 200, self.get_y())
            self.ln(4)

        def footer(self):
            self.set_y(-15)
            self.set_font('DejaVu', '', 10)
            self.set_text_color(100, 100, 100)
            self.cell(0, 10, f'Halaman {self.page_no()}', align='C')

    pdf = PDF()
    pdf.add_font('DejaVu', '', os.path.join('fonts', 'DejaVuSans.ttf'), uni=True)
    pdf.set_font('DejaVu', '', 12)
    pdf.add_page()
    pdf.set_fill_color(30, 64, 175)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(40, 10, "ID Pasien", border=1, align='C', fill=True)
    pdf.cell(120, 10, "Nama Pasien", border=1, align='C', fill=True)
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    for row in pasien:
        pdf.cell(40, 10, str(row['id_pasien_zhavira']), border=1, align='C')
        pdf.cell(120, 10, row['nama_zhavira'], border=1)
        pdf.ln()
    pdf_path = "laporan_pasien.pdf"
    pdf.output(pdf_path)
    return send_file(pdf_path, as_attachment=True)

@app.route("/cetak_transaksi")
def cetak_transaksi():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT id_transaksi_zhavira, id_rawat_zhavira, id_pasien_zhavira, nama_pasien_zhavira, id_kamar_zhavira, harga_zhavira, tgl_masuk_zhavira, tgl_keluar_zhavira, total_biaya_zhavira, status_pembayaran_zhavira, tgl_zhavira FROM tb_transaksi_zhavira')
    transaksi = cursor.fetchall()

    class PDF(FPDF):
        def header(self):
            self.set_font('DejaVu', '', 16)
            self.set_text_color(30, 64, 175)
            self.cell(0, 10, "Laporan Data Transaksi", ln=True, align='C')
            self.ln(2)
            self.set_draw_color(30, 64, 175)
            self.set_line_width(1)
            self.line(10, self.get_y(), 200, self.get_y())
            self.ln(4)

        def footer(self):
            self.set_y(-15)
            self.set_font('DejaVu', '', 10)
            self.set_text_color(100, 100, 100)
            self.cell(0, 10, f'Halaman {self.page_no()}', align='C')

    pdf = PDF()
    pdf.add_font('DejaVu', '', os.path.join('fonts', 'DejaVuSans.ttf'), uni=True)
    pdf.set_font('DejaVu', '', 12)
    pdf.add_page()
    pdf.set_fill_color(30, 64, 175)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(40, 10, "ID Transaksi", border=1, align='C', fill=True)
    pdf.cell(120, 10, "Id Rawat", border=1, align='C', fill=True)
    pdf.cell(40, 10, "ID Pasien", border=1, align='C', fill=True)
    pdf.cell(120, 10, "Nama Pasien", border=1, align='C', fill=True)
    pdf.cell(40, 10, "ID Kamar", border=1, align='C', fill=True)
    pdf.cell(120, 10, "Harga", border=1, align='C', fill=True)
    pdf.cell(40, 10, "Tanggal Masuk", border=1, align='C', fill=True)
    pdf.cell(120, 10, "Tanggal Keluar", border=1, align='C', fill=True)
    pdf.cell(40, 10, "Total Biaya", border=1, align='C', fill=True)
    pdf.cell(120, 10, "Status Pembayaran", border=1, align='C', fill=True)
    pdf.cell(40, 10, "Tanggal", border=1, align='C', fill=True)
    pdf.ln()
    pdf.set_text_color(0, 0, 0)
    for row in transaksi:
        pdf.cell(40, 10, str(row['id_transaksi_zhavira']), border=1, align='C')
        pdf.cell(40, 10, str(row['id_rawat_zhavira']), border=1, align='C')
        pdf.cell(40, 10, str(row['id_pasien_zhavira']), border=1, align='C')
        pdf.cell(120, 10, row['nama_pasien_zhavira'], border=1)
        pdf.cell(40, 10, str(row['id_kamar_zhavira']), border=1, align='C')
        pdf.cell(120, 10, str(row['harga_zhavira']), border=1, align='C')
        pdf.cell(120, 10, str(row['tgl_masuk_zhavira']), border=1, align='C')
        pdf.cell(120, 10, str(row['tgl_keluar_zhavira']), border=1, align='C')
        pdf.cell(120, 10, str(row['total_biaya_zhavira']), border=1, align='C')
        pdf.cell(120, 10, row['status_pembayaran_zhavira'], border=1)
        pdf.cell(120, 10, str(row['tgl_zhavira']), border=1, align='C')
        pdf.ln()
    pdf_path = "laporan_transaksi.pdf"
    pdf.output(pdf_path)
    return send_file(pdf_path, as_attachment=True)


@app.route('/bayar/<id_rawat_zhavira>')
def proses_bayar(id_rawat):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT ri.*, k.harga_zhavira
        FROM tb_rawat_inap_zhavira ri 
        JOIN tb_kamar_zhavira k ON ri.id_kamar_zhavira = k.id_kamar_zhavira
        WHERE ri.id_rawat_zhavira = %s""", (id_rawat_zhavira,))
    row = cursor.fetchone()
    
    if row:
        selisih = row['tgl_keluar_zhavira'] - row['tgl_masuk_zhavira']
        durasi = max(selisih.days, 1)
        total_biaya = durasi * row['harga_zhavira']
        tgl_skrg = datetime.now().strftime('%Y-%m-%d')
        
        sql = "INSERT INTO tb_transaksi_zhavira (id_pasien_zhavira, total_biaya_zhavira, status_pembayaran_zhavira, tgl_zhavira) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (row['id_pasien_zhavira'], total_biaya_zhavira, 1, tgl_skrg))
        conn.commit()
        flash(f"Transaksi Berhasil! Total Biaya: Rp {total_biaya_zhavira:,.0f}")
    
    cursor.close()
    conn.close()
    return redirect('/transaksi')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login_rawat'))
    
if __name__ == '__main__':
    app.run(debug=True)