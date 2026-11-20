"""
Dataset generation engine for Universitas Indonesia (UI) Study Programs Directory.
Generates comprehensive prodi catalog across S1, Vokasi (D3/D4), and Pascasarjana (S2/S3)
with faculty structures, campuses (Depok & Salemba), accreditation (national & international),
quotas, curriculum, and career pathways.
Zero emoji compliance strictly enforced.
"""

import json
import csv
import os
import datetime

def _csv_safe(value):
    """Neutralise spreadsheet formula injection in exported CSV cells."""
    if isinstance(value, str) and value[:1] in ("=", "+", "-", "@", chr(9), chr(13)):
        return chr(39) + value
    return value


# Root paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(ROOT_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

UI_METADATA = {
    "universitas": "Universitas Indonesia",
    "universitas_en": "University of Indonesia",
    "singkatan": "UI",
    "motto": "Veritas, Probitas, Iustitia",
    "tahun_berdiri": 1849,
    "rektor": "Prof. Ari Kuncoro, S.E., M.A., Ph.D.",
    "website_utama": "https://www.ui.ac.id",
    "portal_spmb": "https://penerimaan.ui.ac.id",
    "kampus": [
        {
            "id": "depok",
            "nama": "Kampus UI Depok",
            "lokasi": "Depok, Jawa Barat",
            "luas": "320 Hektar",
            "deskripsi": "Kampus utama hijau dengan danau-danau kampus, stasiun KRL terintegrasi, dan mayoritas fakultas sains, teknik, humaniora, dan vokasi."
        },
        {
            "id": "salemba",
            "nama": "Kampus UI Salemba",
            "lokasi": "Jakarta Pusat, DKI Jakarta",
            "luas": "12 Hektar",
            "deskripsi": "Kampus bersejarah di jantung Jakarta, pusat fakultas kedokteran, kedokteran gigi, dan sekolah pascasarjana multidisiplin."
        }
    ],
    "jalur_masuk": [
        "SNBP (Seleksi Nasional Berdasarkan Prestasi)",
        "SNBT (Seleksi Nasional Berdasarkan Tes / UTBK)",
        "SIMAK UI (Seleksi Masuk UI Jalur Mandiri Ujian Tulis)",
        "Talent Scouting / PPKB (Jalur Prestasi Rapor Khusus UI)"
    ],
    "akreditasi_internasional_list": ["AACSB", "ABET", "IABEE", "AUN-QA", "ASIIN", "RSC"]
}

# Master List of Study Programs
RAW_PRODI = [
    # =========================================================================
    # 1. FAKULTAS KEDOKTERAN (FK) - Salemba & Depok
    # =========================================================================
    {
        "id": "s1-pendidikan-dokter",
        "kode": "01101",
        "nama": "Pendidikan Dokter",
        "nama_en": "Medical Doctor Education",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Kesehatan",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Fakultas Kedokteran", "fakultas_singkatan": "FK",
        "akreditasi": "Unggul", "akreditasi_skor": "382",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 250, "dt_snbp": 50, "dt_snbt": 75, "dt_simak": 125,
        "website": "https://fk.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 20.000.000)",
        "deskripsi": {
            "id": "Program studi kedokteran tertua dan terbaik di Indonesia, menghasilkan dokter profesional berstandar global dengan keunggulan riset translasi dan etika klinis.",
            "en": "The oldest and premier medical education program in Indonesia, cultivating world-class physicians with excellence in clinical translational research and medical ethics."
        },
        "fokus": {
            "id": ["Biologi Sel & Genetika Manusia", "Patologi & Farmakologi Klinis", "Rotasi Klinik Kepaniteraan Komprehensif", "Manajemen Kesehatan Komunitas"],
            "en": ["Cell Biology & Human Genetics", "Clinical Pathology & Pharmacology", "Comprehensive Clinical Clerkships", "Community Health Management"]
        },
        "karir": {
            "id": ["Dokter Umum Rumah Sakit / Klinik", "Kandidat Dokter Spesialis", "Peneliti Biomedik & Genomik", "Konsultan Manajemen Fasilitas Kesehatan"],
            "en": ["General Hospital / Clinical Physician", "Medical Specialist Resident", "Biomedical & Genomics Researcher", "Healthcare Management Consultant"]
        }
    },
    {
        "id": "s2-ilmu-biomedik",
        "kode": "01201",
        "nama": "Ilmu Biomedik",
        "nama_en": "Biomedical Sciences",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Kesehatan",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Fakultas Kedokteran", "fakultas_singkatan": "FK",
        "akreditasi": "Unggul", "akreditasi_skor": "376",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 40, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 40,
        "website": "https://fk.ui.ac.id/biomedik",
        "ukt_rentang": "Rp 15.000.000 - Rp 25.000.000 per semester",
        "deskripsi": {
            "id": "Program pascasarjana interdisipliner pendalaman biologi molekuler, imunologi, virologi, dan farmakoterapi penyakit manusia.",
            "en": "Interdisciplinary postgraduate program specializing in molecular biology, immunology, virology, and human pharmacotherapy."
        },
        "fokus": {
            "id": ["Genomika & Proteomika Kedokteran", "Imunologi Molekuler Penyakit Tropis", "Kultur Sel & Terapi Genetik", "Biostatistika Biomedik"],
            "en": ["Medical Genomics & Proteomics", "Molecular Immunology of Tropical Diseases", "Cell Culture & Gene Therapy", "Biomedical Biostatistics"]
        },
        "karir": {
            "id": ["Peneliti Riset Kedokteran Molekuler", "Dosen Pendidikan Tinggi Kedokteran", "Ilmuwan Riset R&D Farmasi", "Konsultan Riset Laboratorium Klinis"],
            "en": ["Molecular Medicine Researcher", "Higher Education Lecturer", "Pharmaceutical R&D Scientist", "Clinical Laboratory Consultant"]
        }
    },
    {
        "id": "s2-kedokteran-kerja",
        "kode": "01202",
        "nama": "Kedokteran Kerja",
        "nama_en": "Occupational Medicine",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Kesehatan",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Fakultas Kedokteran", "fakultas_singkatan": "FK",
        "akreditasi": "Unggul", "akreditasi_skor": "370",
        "akreditasi_internasional": [],
        "daya_tampung": 30, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 30,
        "website": "https://fk.ui.ac.id",
        "ukt_rentang": "Rp 16.000.000 - Rp 26.000.000 per semester",
        "deskripsi": {
            "id": "Pendidikan klinis spesialisasi manajemen kesehatan tenaga kerja, toksikologi okupasi, ergonomi, dan keselamatan kerja korporasi.",
            "en": "Clinical postgraduate education focusing on workforce health management, occupational toxicology, ergonomics, and corporate occupational safety."
        },
        "fokus": {
            "id": ["Toksikologi Industri & Lingkungan Kerja", "Ergonomi & Pencegahan Cidera", "Surveilans Kesehatan Kerja Korporasi", "Hukum & Regulasi K3"],
            "en": ["Industrial & Environmental Toxicology", "Ergonomics & Injury Prevention", "Corporate Occupational Surveillance", "Occupational Health Law & Policy"]
        },
        "karir": {
            "id": ["Corporate Medical Doctor", "Kepala Divisi K3 Perusahaan Multinasional", "Auditor Kesehatan Kerja", "Konsultan Ergonomi Industri"],
            "en": ["Corporate Medical Doctor", "HSE / Occupational Health Director", "Occupational Health Auditor", "Industrial Ergonomics Consultant"]
        }
    },
    {
        "id": "s3-ilmu-kedokteran",
        "kode": "01301",
        "nama": "Ilmu Kedokteran",
        "nama_en": "Doctor of Medical Sciences",
        "jenjang": "S3", "kategori": "Doktor", "rumpun": "Kesehatan",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Fakultas Kedokteran", "fakultas_singkatan": "FK",
        "akreditasi": "Unggul", "akreditasi_skor": "385",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 35, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 35,
        "website": "https://fk.ui.ac.id",
        "ukt_rentang": "Rp 25.000.000 - Rp 35.000.000 per semester",
        "deskripsi": {
            "id": "Jenjang doktoral tertinggi untuk mencetak ilmuwan klinis penemu inovasi medis dan pengambil kebijakan kesehatan nasional.",
            "en": "Terminal doctoral program preparing top clinical-scientists for clinical innovation and strategic national health leadership."
        },
        "fokus": {
            "id": ["Translational Medicine", "Clinical Trials Phase I-IV", "Precision Healthcare Innovation", "Global Public Health Policy"],
            "en": ["Translational Medicine", "Clinical Trials Phase I-IV", "Precision Healthcare Innovation", "Global Public Health Policy"]
        },
        "karir": {
            "id": ["Principal Investigator Riset Klinis", "Guru Besar / Profesor Kedokteran", "Direktur Riset Rumah Sakit Nasional", "Penasihat Kebijakan Kesehatan WHO/Kemenkes"],
            "en": ["Clinical Research Principal Investigator", "Professor of Medicine", "National Hospital Research Director", "WHO / Health Ministry Policy Advisor"]
        }
    },

    # =========================================================================
    # 2. FAKULTAS KEDOKTERAN GIGI (FKG) - Salemba
    # =========================================================================
    {
        "id": "s1-pendidikan-dokter-gigi",
        "kode": "02101",
        "nama": "Pendidikan Dokter Gigi",
        "nama_en": "Dental Medicine",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Kesehatan",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Fakultas Kedokteran Gigi", "fakultas_singkatan": "FKG",
        "akreditasi": "Unggul", "akreditasi_skor": "375",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 140, "dt_snbp": 28, "dt_snbt": 42, "dt_simak": 70,
        "website": "https://fkg.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 18.000.000)",
        "deskripsi": {
            "id": "Pendidikan dokter gigi unggul yang memadukan keahlian bedah mulut, restorasi estetika, serta teknologi prostodontik modern.",
            "en": "Pioneering dental medicine degree integrating oral surgery, aesthetic restoration, and modern prosthodontic digital dentistry."
        },
        "fokus": {
            "id": ["Konservasi Gigi & Endodonsia", "Ortodonsia & Bedah Mulut", "Periodonsia & Kesehatan Gigi Anak", "Biomaterial Kedokteran Gigi"],
            "en": ["Conservative Dentistry & Endodontics", "Orthodontics & Oral Maxillofacial Surgery", "Periodontics & Pediatric Dentistry", "Dental Biomaterials"]
        },
        "karir": {
            "id": ["Dokter Gigi Praktik / Rumah Sakit", "Kandidat Spesialis Konservasi / Ortodonsia", "Peneliti Biomaterial Gigi", "Manajer Klinik Gigi Mandiri"],
            "en": ["Clinical Dental Practitioner", "Dental Specialist Resident", "Dental Biomaterials Researcher", "Private Dental Clinic Director"]
        }
    },
    {
        "id": "s2-ilmu-kedokteran-gigi-komunitas",
        "kode": "02201",
        "nama": "Ilmu Kedokteran Gigi Komunitas",
        "nama_en": "Community Oral Health",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Kesehatan",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Fakultas Kedokteran Gigi", "fakultas_singkatan": "FKG",
        "akreditasi": "Unggul", "akreditasi_skor": "368",
        "akreditasi_internasional": [],
        "daya_tampung": 20, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 20,
        "website": "https://fkg.ui.ac.id",
        "ukt_rentang": "Rp 14.000.000 - Rp 22.000.000 per semester",
        "deskripsi": {
            "id": "Studi pascasarjana perencanaan program kesehatan gigi masyarakat, epidemiologi oral, dan advokasi kebijakan publik gigi.",
            "en": "Postgraduate program in community dental healthcare planning, oral epidemiology, and public dental advocacy."
        },
        "fokus": {
            "id": ["Epidemiologi Kesehatan Mulut Masyarakat", "Manajemen Puskesmas & Klinik Oral", "Kebijakan Gigi & Mulut Nasional", "Promosi Kesehatan Gigi Sekolah"],
            "en": ["Oral Public Health Epidemiology", "Community Health Center Management", "National Oral Health Policy", "School Oral Health Promotion"]
        },
        "karir": {
            "id": ["Manajer Program Kesehatan Gigi Daerah", "Konsultan Kebijakan Oral Kemenkes", "Dosen Kedokteran Gigi Komunitas", "Peneliti Kesehatan Publik"],
            "en": ["Public Oral Health Program Director", "Ministry Dental Policy Consultant", "Dental Public Health Lecturer", "Community Health Researcher"]
        }
    },

    # =========================================================================
    # 3. FAKULTAS FARMASI (FF) - Depok
    # =========================================================================
    {
        "id": "s1-farmasi",
        "kode": "03101",
        "nama": "Farmasi",
        "nama_en": "Pharmacy",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Farmasi", "fakultas_singkatan": "FF",
        "akreditasi": "Unggul", "akreditasi_skor": "377",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 120, "dt_snbp": 24, "dt_snbt": 36, "dt_simak": 60,
        "website": "https://farmasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Pendidikan farmasi komprehensif mengintegrasikan kimia medisinal, formulasi obat biologi, teknologi sediaan nano, dan farmasi klinis rumah sakit.",
            "en": "Comprehensive pharmaceutical education integrating medicinal chemistry, biological drug formulations, nano-drug delivery, and clinical hospital pharmacy."
        },
        "fokus": {
            "id": ["Kimia Medisinal & Desain Obat Komputasi", "Teknologi Formulasi Sediaan Farmasi", "Farmakologi & Toksikologi Molekuler", "Farmasi Klinis & Farmakovigilans"],
            "en": ["Medicinal Chemistry & Drug Design", "Pharmaceutical Formulation Technology", "Molecular Pharmacology & Toxicology", "Clinical Pharmacy & Pharmacovigilance"]
        },
        "karir": {
            "id": ["Formulator R&D Industri Farmasi", "Apoteker Rumah Sakit & Klinis", "Regulatory Affairs Specialist", "Peneliti Bahan Alam & Fitofarmaka"],
            "en": ["Pharmaceutical Formulation R&D Scientist", "Clinical Hospital Pharmacist", "Regulatory Affairs Specialist", "Natural Medicine Researcher"]
        }
    },
    {
        "id": "s2-ilmu-farmasi",
        "kode": "03201",
        "nama": "Ilmu Farmasi",
        "nama_en": "Pharmaceutical Sciences",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Farmasi", "fakultas_singkatan": "FF",
        "akreditasi": "Unggul", "akreditasi_skor": "372",
        "akreditasi_internasional": [],
        "daya_tampung": 40, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 40,
        "website": "https://farmasi.ui.ac.id",
        "ukt_rentang": "Rp 15.000.000 - Rp 23.000.000 per semester",
        "deskripsi": {
            "id": "Program pascasarjana pengembangan sediaan obat canggih, bioanalisis, dan isolasi senyawa aktif bahan hayati Indonesia.",
            "en": "Master of Pharmaceutical Sciences focusing on advanced drug design, bioanalysis, and bioactive compound isolation."
        },
        "fokus": {
            "id": ["Sistem Penghantaran Obat Tertarget (NDDS)", "Analisis Biofarmasetika & Stabilitas", "Bioteknologi Farmasi & Vaksin", "Pengembangan Fitomedika"],
            "en": ["Targeted Novel Drug Delivery Systems", "Biopharmaceutics & Stability Analysis", "Pharmaceutical Biotechnology & Vaccines", "Phytomedicine Development"]
        },
        "karir": {
            "id": ["Lead Scientist R&D Industri Vaksin/Obat", "Auditor Mutu BPOM / GMP Farmasi", "Dosen Ilmu Farmasi", "Konsultan Formulasi Kosmetik & Herbal"],
            "en": ["Lead Formulation Scientist", "BPOM / GMP Quality Auditor", "Pharmaceutical Sciences Lecturer", "Herbal & Cosmetic Consultant"]
        }
    },

    # =========================================================================
    # 4. FAKULTAS KESEHATAN MASYARAKAT (FKM) - Depok
    # =========================================================================
    {
        "id": "s1-kesehatan-masyarakat",
        "kode": "04101",
        "nama": "Kesehatan Masyarakat",
        "nama_en": "Public Health",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Kesehatan Masyarakat", "fakultas_singkatan": "FKM",
        "akreditasi": "Unggul", "akreditasi_skor": "379",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 150, "dt_snbp": 30, "dt_snbt": 45, "dt_simak": 75,
        "website": "https://fkm.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.000.000)",
        "deskripsi": {
            "id": "Mempelajari promosi kesehatan, epidemiologi pencegahan penyakit, analisis data biostatistika, dan perumusan kebijakan kesehatan nasional.",
            "en": "Focuses on health promotion, disease prevention epidemiology, biostatistical analytics, and health systems policy design."
        },
        "fokus": {
            "id": ["Epidemiologi Penyakit Menular & Kronis", "Biostatistika & Analisis Data Kesehatan", "Kebijakan & Manajemen Asuransi Kesehatan", "Promosi Kesehatan Komunitas"],
            "en": ["Infectious & Chronic Disease Epidemiology", "Biostatistics & Health Data Analytics", "Health Insurance Policy & Management", "Community Health Promotion"]
        },
        "karir": {
            "id": ["Epidemiolog Lapangan / Data Analyst", "Health Policy Officer di WHO / UNICEF / Kemenkes", "Manajer Program Kesehatan Korporasi", "Konsultan Manajemen Asuransi Kesehatan"],
            "en": ["Field Epidemiologist / Health Analyst", "Health Policy Specialist at WHO/UNICEF", "Corporate Health Program Manager", "Health Insurance Management Consultant"]
        }
    },
    {
        "id": "s1-gizi",
        "kode": "04102",
        "nama": "Gizi",
        "nama_en": "Nutrition Sciences",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Kesehatan Masyarakat", "fakultas_singkatan": "FKM",
        "akreditasi": "Unggul", "akreditasi_skor": "374",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 80, "dt_snbp": 16, "dt_snbt": 24, "dt_simak": 40,
        "website": "https://fkm.ui.ac.id/gizi",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.000.000)",
        "deskripsi": {
            "id": "Studi nutrisi klinis, pencegahan stunting, intervensi dietetik medis, dan manajemen sistem penyelenggaraan pangan institusi.",
            "en": "Clinical nutrition, stunting intervention, medical dietetics, and institutional foodservice nutrition management."
        },
        "fokus": {
            "id": ["Nutrisi Klinis & Diet Terapi Penyakit", "Gizi Kesehatan Masyarakat & Stunting", "Teknologi Penyelenggaraan Makanan Rumah Sakit", "Metabolisme Makro-Mikronutrien"],
            "en": ["Clinical Nutrition & Medical Diet Therapy", "Public Health Nutrition & Stunting", "Hospital Foodservice Systems", "Macro-Micronutrient Metabolism"]
        },
        "karir": {
            "id": ["Nutrisionis / Dietisien Rumah Sakit", "Konsultan Nutrisi Olahraga & Kebugaran", "Program Officer Gizi UNICEF / NGO", "R&D Nutritionist Industri Pangan"],
            "en": ["Hospital Dietitian / Nutritionist", "Sports Nutrition Consultant", "Public Nutrition Officer at UNICEF/NGOs", "Food Industry R&D Nutritionist"]
        }
    },
    {
        "id": "s1-kesehatan-lingkungan",
        "kode": "04103",
        "nama": "Kesehatan Lingkungan",
        "nama_en": "Environmental Health",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Kesehatan Masyarakat", "fakultas_singkatan": "FKM",
        "akreditasi": "Unggul", "akreditasi_skor": "369",
        "akreditasi_internasional": [],
        "daya_tampung": 70, "dt_snbp": 14, "dt_snbt": 21, "dt_simak": 35,
        "website": "https://fkm.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.000.000)",
        "deskripsi": {
            "id": "Mengkaji pengaruh kualitas udara, air, limbah berbahaya, dan vektor penyakit terhadap derajat kesehatan penduduk.",
            "en": "Analyzes the impacts of air quality, sanitation, hazardous waste, and vector-borne agents on population health."
        },
        "fokus": {
            "id": ["Analisis Risiko Kesehatan Lingkungan (ARKL)", "Pengendalian Kualitas Air & Sanitasi", "Pengelolaan Limbah Medis & Toksik", "Klimatologi & Penyakit Tropis"],
            "en": ["Environmental Health Risk Assessment", "Water Quality & Sanitation Engineering", "Medical & Hazardous Waste Management", "Climate Change & Vector Dynamics"]
        },
        "karir": {
            "id": ["Sanitarian / Environmental Health Specialist", "Auditor AMDAL & Lingkungan Rumah Sakit", "HSE Specialist Industri Energi", "Konsultan Pengendalian Vektor Penyakit"],
            "en": ["Environmental Health Officer", "Hospital Environmental Auditor", "Industrial HSE Specialist", "Vector Control Consultant"]
        }
    },
    {
        "id": "s1-k3",
        "kode": "04104",
        "nama": "Keselamatan dan Kesehatan Kerja",
        "nama_en": "Occupational Health and Safety",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Kesehatan Masyarakat", "fakultas_singkatan": "FKM",
        "akreditasi": "Unggul", "akreditasi_skor": "376",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 75, "dt_snbp": 15, "dt_snbt": 22, "dt_simak": 38,
        "website": "https://fkm.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.500.000)",
        "deskripsi": {
            "id": "Program studi pelopor keselamatan kerja di Indonesia, mengkaji pencegahan kecelakaan industri, higyene industri, dan manajemen risiko tempat kerja.",
            "en": "Pioneering occupational safety degree examining industrial hazard prevention, occupational hygiene, and workplace risk management systems."
        },
        "fokus": {
            "id": ["Manajemen Risiko Bahaya & HAZOP", "Higienitas Industri & Pengukuran Emisi", "Ergonomi & Pencegahan Penyakit Akibat Kerja", "Sistem Manajemen K3 (SMK3 & ISO 45001)"],
            "en": ["Hazard Risk Management & HAZOP", "Industrial Hygiene & Workplace Monitoring", "Ergonomics & Work-Related Disease Control", "OHS Management Systems (ISO 45001)"]
        },
        "karir": {
            "id": ["Safety Engineer / Officer Migas & Manufaktur", "Industrial Hygienist", "Auditor Sistem Manajemen K3", "Lead HSE Inspector Konstruksi"],
            "en": ["HSE Engineer / Safety Officer", "Certified Industrial Hygienist", "ISO 45001 Lead Auditor", "Construction Safety Inspector"]
        }
    },

    # =========================================================================
    # 5. FAKULTAS ILMU KEPERAWATAN (FIK) - Depok
    # =========================================================================
    {
        "id": "s1-ilmu-keperawatan",
        "kode": "05101",
        "nama": "Ilmu Keperawatan",
        "nama_en": "Nursing Science",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Keperawatan", "fakultas_singkatan": "FIK",
        "akreditasi": "Unggul", "akreditasi_skor": "375",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 140, "dt_snbp": 28, "dt_snbt": 42, "dt_simak": 70,
        "website": "https://nursing.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Pendidikan keperawatan modern berfokus pada asuhan keperawatan holistik berbasis bukti (evidence-based nursing), kepemimpinan klinis, dan keselamatan pasien.",
            "en": "Modern nursing education rooted in evidence-based holistic nursing care, clinical nursing leadership, and patient safety standards."
        },
        "fokus": {
            "id": ["Keperawatan Medikal Bedah Kritis", "Keperawatan Anak & Maternitas", "Keperawatan Jiwa & Komunitas", "Manajemen Kepemimpinan Keperawatan"],
            "en": ["Critical Care Medical-Surgical Nursing", "Pediatric & Maternity Nursing", "Psychiatric & Community Mental Health", "Nursing Leadership & Management"]
        },
        "karir": {
            "id": ["Perawat Profesional Rumah Sakit Internasional", "Clinical Nurse Specialist / Nurse Educator", "Manajer Mutu Pelayanan Keperawatan", "Healthcare Case Manager"],
            "en": ["International Registered Nurse (RN)", "Clinical Nurse Specialist", "Nursing Quality Director", "Healthcare Case Manager"]
        }
    },
    {
        "id": "s2-ilmu-keperawatan",
        "kode": "05201",
        "nama": "Ilmu Keperawatan",
        "nama_en": "Master of Nursing",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Keperawatan", "fakultas_singkatan": "FIK",
        "akreditasi": "Unggul", "akreditasi_skor": "371",
        "akreditasi_internasional": [],
        "daya_tampung": 45, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 45,
        "website": "https://nursing.ui.ac.id",
        "ukt_rentang": "Rp 14.000.000 - Rp 20.000.000 per semester",
        "deskripsi": {
            "id": "Pendalaman kepemimpinan asuhan keperawatan lanjut, manajemen ruang rawat inap, dan riset intervensi klinis keperawatan.",
            "en": "Advanced nursing practice leadership, inpatient ward administration, and clinical nursing intervention research."
        },
        "fokus": {
            "id": ["Advance Practice Nursing (APN)", "Riset Intervensi Keperawatan Berkelanjutan", "Manajemen Mutu Pelayanan Rumah Sakit", "Bioetika & Advokasi Keperawatan"],
            "en": ["Advanced Practice Nursing (APN)", "Intervention Nursing Research", "Hospital Healthcare Quality Management", "Nursing Bioethics & Patient Advocacy"]
        },
        "karir": {
            "id": ["Kepala Bidang Keperawatan Rumah Sakit", "Dosen Keperawatan Perguruan Tinggi", "Konsultan Pelayanan Homecare Mandiri", "Peneliti Keperawatan Klinis"],
            "en": ["Hospital Director of Nursing", "Higher Education Nursing Lecturer", "Home Healthcare Clinical Consultant", "Clinical Nursing Researcher"]
        }
    },

    # =========================================================================
    # 6. FAKULTAS MATEMATIKA DAN ILMU PENGETAHUAN ALAM (FMIPA) - Depok
    # =========================================================================
    {
        "id": "s1-matematika",
        "kode": "06101",
        "nama": "Matematika",
        "nama_en": "Mathematics",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Matematika dan Ilmu Pengetahuan Alam", "fakultas_singkatan": "FMIPA",
        "akreditasi": "Unggul", "akreditasi_skor": "374",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 85, "dt_snbp": 17, "dt_snbt": 25, "dt_simak": 43,
        "website": "https://sci.ui.ac.id/matematika",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Mempelajari struktur abstrak aljabar, kalkulus tingkat tinggi, analisis matematika murni, serta pemodelan matematika optimasi terapan.",
            "en": "Covers algebraic abstract structures, advanced calculus, pure mathematical analysis, and applied mathematical optimization modeling."
        },
        "fokus": {
            "id": ["Aljabar Abstrak & Teori Bilangan", "Analisis Real & Kompleks", "Pemodelan Matematika Sistem Dinamis", "Riset Operasi & Optimasi Algoritma"],
            "en": ["Abstract Algebra & Number Theory", "Real & Complex Analysis", "Mathematical Dynamic Modeling", "Operations Research & Optimization"]
        },
        "karir": {
            "id": ["Quantitative Financial Analyst (Quant)", "Data Scientist / Machine Learning Modeler", "Operations Research Specialist", "Akademisi Matematika"],
            "en": ["Quantitative Financial Analyst (Quant)", "Data Scientist / ML Modeler", "Operations Research Specialist", "Mathematics Researcher"]
        }
    },
    {
        "id": "s1-aktuaria",
        "kode": "06102",
        "nama": "Ilmu Aktuaria",
        "nama_en": "Actuarial Science",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Matematika dan Ilmu Pengetahuan Alam", "fakultas_singkatan": "FMIPA",
        "akreditasi": "Unggul", "akreditasi_skor": "378",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 60, "dt_snbp": 12, "dt_snbt": 18, "dt_simak": 30,
        "website": "https://sci.ui.ac.id/aktuaria",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.500.000)",
        "deskripsi": {
            "id": "Program studi paling selektif di rumpun sains, mengintegrasikan matematika probabilitas, analisis risiko asuransi, dan pemodelan keuangan jangka panjang.",
            "en": "Hyper-selective science program applying probability mathematics, actuarial risk analysis, and quantitative long-term financial modeling."
        },
        "fokus": {
            "id": ["Matematika Asuransi Jiwa & Umum", "Teori Risiko & Teori Kredibilitas", "Matematika Keuangan & Portofolio Investasi", "Pemodelan Stokastik dan Dana Pensiun"],
            "en": ["Life & General Insurance Mathematics", "Risk Theory & Credibility Analysis", "Financial Mathematics & Investments", "Stochastic Modeling & Pension Funds"]
        },
        "karir": {
            "id": ["Aktuaris (Fellow of Society of Actuaries Indonesia)", "Financial Risk Manager (FRM)", "Underwriting Specialist", "Portfolio & Investment Strategist"],
            "en": ["Certified Actuary (FSAI / ASAI)", "Financial Risk Manager (FRM)", "Insurance Underwriting Specialist", "Investment & Portfolio Strategist"]
        }
    },
    {
        "id": "s1-fisika",
        "kode": "06103",
        "nama": "Fisika",
        "nama_en": "Physics",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Matematika dan Ilmu Pengetahuan Alam", "fakultas_singkatan": "FMIPA",
        "akreditasi": "Unggul", "akreditasi_skor": "371",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 90, "dt_snbp": 18, "dt_snbt": 27, "dt_simak": 45,
        "website": "https://physics.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Pendidikan dasar fisika komputasi, fisika material maju, instrumentasi nuklir, dan fisika medis untuk aplikasi radioterapi rumah sakit.",
            "en": "Fundamental and applied physics covering computational mechanics, advanced materials, nuclear instrumentation, and clinical medical physics."
        },
        "fokus": {
            "id": ["Fisika Kuantum & Material Maju", "Fisika Medis & Radiologi Klinis", "Fisika Komputasi & Simulasi Monte Carlo", "Instrumentasi Elektronika & Sensor"],
            "en": ["Quantum Physics & Condensed Matter", "Medical Physics & Radiotherapy", "Computational Physics & Monte Carlo Simulation", "Electronic Sensors & Instrumentation"]
        },
        "karir": {
            "id": ["Fisikawan Medis Rumah Sakit (Medical Physicist)", "Semiconductor & Materials Engineer", "Peneliti Energi & Badan Riset (BRIN)", "Data & Modeling Scientist"],
            "en": ["Clinical Medical Physicist", "Semiconductor & Materials Scientist", "BRIN Energy / Nuclear Researcher", "Scientific Data Modeler"]
        }
    },
    {
        "id": "s1-kimia",
        "kode": "06104",
        "nama": "Kimia",
        "nama_en": "Chemistry",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Matematika dan Ilmu Pengetahuan Alam", "fakultas_singkatan": "FMIPA",
        "akreditasi": "Unggul", "akreditasi_skor": "375",
        "akreditasi_internasional": ["RSC", "AUN-QA"],
        "daya_tampung": 90, "dt_snbp": 18, "dt_snbt": 27, "dt_simak": 45,
        "website": "https://chem.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Terakreditasi internasional Royal Society of Chemistry (RSC), mendalami sintesis organik, kimia analitik instrumentasi, dan katalisis hijau.",
            "en": "RSC-accredited chemistry degree focusing on organic synthesis, advanced chemical instrumentation, and green catalysis."
        },
        "fokus": {
            "id": ["Kimia Organik & Sintesis Obat", "Spektroskopi & Kromatografi Lanjut", "Kimia Material Polimer & Nanoteknologi", "Kimia Lingkungan & Remediasi Limbah"],
            "en": ["Organic Synthesis & Molecular Design", "Advanced Spectroscopy & Chromatography", "Polymer Chemistry & Nanotechnology", "Environmental Chemistry & Remediation"]
        },
        "karir": {
            "id": ["Quality Control / R&D Chemist Industri Kimia", "Analis Forensik & Toksikologi", "Chemical Regulatory Specialist", "Peneliti Katalis Energi Bersih"],
            "en": ["Industrial Chemical R&D Chemist", "Forensic & Toxicology Analyst", "Chemical Regulatory Specialist", "Clean Energy Catalyst Researcher"]
        }
    },
    {
        "id": "s1-biologi",
        "kode": "06105",
        "nama": "Biologi",
        "nama_en": "Biology",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Matematika dan Ilmu Pengetahuan Alam", "fakultas_singkatan": "FMIPA",
        "akreditasi": "Unggul", "akreditasi_skor": "372",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 90, "dt_snbp": 18, "dt_snbt": 27, "dt_simak": 45,
        "website": "https://bio.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Eksplorasi keanekaragaman hayati tropis Indonesia, rekayasa genetika molekuler, bioinformatika, dan bioteknologi mikrobial.",
            "en": "Exploration of Indonesian tropical megabiodiversity, molecular genetic engineering, bioinformatics, and microbial biotechnology."
        },
        "fokus": {
            "id": ["Biologi Molekuler & Rekayasa Genom", "Ekologi Biodiversitas & Konservasi Tropis", "Mikrobiologi Industri & Fermentasi", "Bioinformatika & Sekuensing DNA"],
            "en": ["Molecular Biology & Genome Editing", "Tropical Biodiversity & Ecology", "Industrial Applied Microbiology", "Bioinformatics & DNA Sequencing"]
        },
        "karir": {
            "id": ["Bioinformatician & Genomic Analyst", "Bioteknolog Industri Pangan / Farmasi", "Konservasionis Alam & Spesies Langka", "Peneliti Biologi BRIN / Balai Riset"],
            "en": ["Bioinformatician & Genomic Analyst", "Biotechnology Industrial Specialist", "Wildlife Conservation Officer", "Biological Research Scientist"]
        }
    },
    {
        "id": "s1-geofisika",
        "kode": "06106",
        "nama": "Geofisika",
        "nama_en": "Geophysics",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Matematika dan Ilmu Pengetahuan Alam", "fakultas_singkatan": "FMIPA",
        "akreditasi": "Unggul", "akreditasi_skor": "368",
        "akreditasi_internasional": [],
        "daya_tampung": 60, "dt_snbp": 12, "dt_snbt": 18, "dt_simak": 30,
        "website": "https://sci.ui.ac.id/geofisika",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Penerapan prinsip fisika dan komputasi untuk eksplorasi energi bumi, mitigasi bencana kegempaan (seismologi), dan panas bumi (geotermal).",
            "en": "Application of physics and computation to subterranean energy exploration, earthquake seismology mitigation, and geothermal energy."
        },
        "fokus": {
            "id": ["Seismologi Refleksi & Akuisisi Data", "Geotermal & Eksplorasi Panas Bumi", "Metode Gravitasi, Magnetik, & Geolistrik", "Pemodelan Mitigasi Bencana Gempa"],
            "en": ["Reflection Seismology & Seismic Processing", "Geothermal Exploration Methods", "Gravity, Magnetic & Resistivity Surveys", "Earthquake Hazard Mitigation Modeling"]
        },
        "karir": {
            "id": ["Exploration Geophysicist (Migas & Geotermal)", "Seismolog / Analis Gempa BMKG", "Geotechnical Site Investigation Specialist", "GIS & Geophysics Data Modeler"],
            "en": ["Exploration Geophysicist", "BMKG Seismological Analyst", "Geotechnical Geophysical Surveyor", "Geophysical Data Modeler"]
        }
    },
    {
        "id": "s1-geografi",
        "kode": "06107",
        "nama": "Geografi",
        "nama_en": "Geography",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Matematika dan Ilmu Pengetahuan Alam", "fakultas_singkatan": "FMIPA",
        "akreditasi": "Unggul", "akreditasi_skor": "370",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 75, "dt_snbp": 15, "dt_snbt": 22, "dt_simak": 38,
        "website": "https://geografi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Spesialisasi penginderaan jauh satelit, Sistem Informasi Geografis (SIG), analisis tata ruang wilayah, dan ketahanan iklim perkotaan.",
            "en": "Specializes in satellite remote sensing, Geographic Information Systems (GIS), spatial planning, and urban climate resilience."
        },
        "fokus": {
            "id": ["Sistem Informasi Geografis Lanjut (GIS)", "Penginderaan Jauh Satelit & Drone", "Perencanaan Tata Ruang Spasial Wilayah", "Geomorfologi & Manajemen Bencana Banjir"],
            "en": ["Advanced GIS & Spatial Analysis", "Drone & Satellite Remote Sensing", "Urban & Regional Spatial Planning", "Geomorphology & Flood Hazard Control"]
        },
        "karir": {
            "id": ["GIS Specialist & Spatial Data Scientist", "Urban & Regional Planner di Bappeda / ATR", "Analis Citra Satelit Badan Informasi Geospasial", "Environmental Impact Analyst"],
            "en": ["GIS Specialist & Spatial Data Scientist", "Urban & Regional Spatial Planner", "Geospatial Satellite Imagery Analyst", "Environmental Impact Consultant"]
        }
    },

    # =========================================================================
    # 7. FAKULTAS TEKNIK (FT) - Depok
    # =========================================================================
    {
        "id": "s1-teknik-sipil",
        "kode": "07101",
        "nama": "Teknik Sipil",
        "nama_en": "Civil Engineering",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik", "fakultas_singkatan": "FT",
        "akreditasi": "Unggul", "akreditasi_skor": "380",
        "akreditasi_internasional": ["AUN-QA", "IABEE"],
        "daya_tampung": 110, "dt_snbp": 22, "dt_snbt": 33, "dt_simak": 55,
        "website": "https://civil.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Perancangan infrastruktur megastruktur tahan gempa, jembatan bentang panjang, rekayasa transportasi cerdas, dan konstruksi hijau berkelanjutan.",
            "en": "Design of earthquake-resilient megastructures, long-span bridges, intelligent transport networks, and green infrastructure."
        },
        "fokus": {
            "id": ["Rekayasa Struktur Beton & Baja Maju", "Geoteknik & Mekanika Tanah Lanjut", "Manajemen Konstruksi & Building Information Modeling (BIM)", "Rekayasa Sumber Daya Air & Pelabuhan"],
            "en": ["Advanced Concrete & Steel Structures", "Geotechnical & Soil Mechanics", "Construction Management & BIM", "Water Resources & Marine Engineering"]
        },
        "karir": {
            "id": ["Structural Engineer Megastruktur", "BIM Specialist / Construction Manager", "Highway & Transport Infrastructure Planner", "Konsultan Pengawasan Konstruksi"],
            "en": ["Structural Engineering Consultant", "BIM Coordinator / Project Manager", "Transport Infrastructure Engineer", "Geotechnical Site Lead"]
        }
    },
    {
        "id": "s1-teknik-mesin",
        "kode": "07102",
        "nama": "Teknik Mesin",
        "nama_en": "Mechanical Engineering",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik", "fakultas_singkatan": "FT",
        "akreditasi": "Unggul", "akreditasi_skor": "381",
        "akreditasi_internasional": ["AUN-QA", "IABEE"],
        "daya_tampung": 105, "dt_snbp": 21, "dt_snbt": 31, "dt_simak": 53,
        "website": "https://mech.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Mempelajari mekanika fluida dan termal, manufaktur presisi, konversi energi terbarukan, dan perancangan kendaraan listrik otomotif.",
            "en": "Thermal-fluid sciences, precision manufacturing, renewable energy conversion, and electric vehicle powertrain engineering."
        },
        "fokus": {
            "id": ["Termodinamika & Konversi Energi Hijau", "Mekanika Material & Desain CAD/CAM/CAE", "Mekatronika & Robotika Manufaktur", "Kendaraan Listrik & Aerodinamika"],
            "en": ["Thermodynamics & Green Energy Conversion", "Computational Mechanics (CAD/CAM/CAE)", "Mechatronics & Robotics Automation", "Electric Vehicles & Aerodynamics"]
        },
        "karir": {
            "id": ["Mechanical Design Engineer", "Pembangkit & Renewable Energy Engineer", "Automotive & EV Powertrain Specialist", "Plant Reliability & Maintenance Engineer"],
            "en": ["Mechanical Design Engineer", "Renewable Energy Plant Engineer", "Automotive & EV Powertrain Specialist", "Plant Reliability Engineer"]
        }
    },
    {
        "id": "s1-teknik-elektro",
        "kode": "07103",
        "nama": "Teknik Elektro",
        "nama_en": "Electrical Engineering",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik", "fakultas_singkatan": "FT",
        "akreditasi": "Unggul", "akreditasi_skor": "382",
        "akreditasi_internasional": ["ABET", "AUN-QA", "IABEE"],
        "daya_tampung": 115, "dt_snbp": 23, "dt_snbt": 34, "dt_simak": 58,
        "website": "https://ee.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.500.000)",
        "deskripsi": {
            "id": "Terakreditasi ABET (Amerika Serikat), mencakup transmisi daya listrik cerdas (smart grid), semikonduktor, telekomunikasi 5G/6G, dan mikroelektronika.",
            "en": "ABET-accredited program advancing smart grid electrical transmission, semiconductors, 5G/6G telecommunications, and microelectronics."
        },
        "fokus": {
            "id": ["Smart Power Grid & Energi Surya", "Telekomunikasi Seluler 5G/6G & Antena", "Sistem Kendali Otomasi Industri", "Mikroelektronika & Perancangan VLSI"],
            "en": ["Smart Grid & Solar Power Systems", "5G/6G Cellular Networks & RF Antennas", "Industrial Automated Control Systems", "Microelectronics & VLSI Integrated Circuits"]
        },
        "karir": {
            "id": ["Power Systems Engineer (PLN / IPP)", "Telecommunication Network Engineer", "Embedded Electronics & Semiconductor Designer", "Automation & SCADA Engineer"],
            "en": ["Power Systems & Smart Grid Engineer", "Telecom Core Network Engineer", "Semiconductor / VLSI Designer", "SCADA Automation Specialist"]
        }
    },
    {
        "id": "s1-teknik-komputer",
        "kode": "07104",
        "nama": "Teknik Komputer",
        "nama_en": "Computer Engineering",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik", "fakultas_singkatan": "FT",
        "akreditasi": "Unggul", "akreditasi_skor": "378",
        "akreditasi_internasional": ["AUN-QA", "IABEE"],
        "daya_tampung": 90, "dt_snbp": 18, "dt_snbt": 27, "dt_simak": 45,
        "website": "https://ee.eng.ui.ac.id/computer",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.500.000)",
        "deskripsi": {
            "id": "Perpaduan rekayasa perangkat keras (hardware) dan sistem tertanam (embedded systems), Internet of Things (IoT), dan komputasi edge AI.",
            "en": "Hardware-software integration specializing in embedded systems, IoT architecture, edge AI acceleration, and system-on-chip."
        },
        "fokus": {
            "id": ["Embedded Systems & RTOS", "Internet of Things (IoT) & Smart Sensors", "Arsitektur Komputer & Akselerator Edge AI", "Keamanan Perangkat Keras (Hardware Security)"],
            "en": ["Embedded Systems & RTOS", "Internet of Things & Wireless Sensors", "Computer Architecture & Edge AI", "Hardware & Firmware Cyber Security"]
        },
        "karir": {
            "id": ["Embedded Firmware Engineer", "IoT Systems Architect", "Edge AI & Hardware Accelerator Specialist", "FPGA & Hardware Verification Engineer"],
            "en": ["Embedded Software / Firmware Engineer", "IoT Solutions Architect", "Edge AI Hardware Specialist", "FPGA & SoC Design Engineer"]
        }
    },
    {
        "id": "s1-teknik-industri",
        "kode": "07105",
        "nama": "Teknik Industri",
        "nama_en": "Industrial Engineering",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik", "fakultas_singkatan": "FT",
        "akreditasi": "Unggul", "akreditasi_skor": "383",
        "akreditasi_internasional": ["AUN-QA", "IABEE"],
        "daya_tampung": 130, "dt_snbp": 26, "dt_snbt": 39, "dt_simak": 65,
        "website": "https://ie.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.500.000)",
        "deskripsi": {
            "id": "Optimasi sistem terintegrasi manusia, mesin, dan material dengan keunggulan riset operasional, rantai pasok global (supply chain), dan analitika bisnis.",
            "en": "Optimization of integrated human, machine, and informational systems through operations research, global supply chains, and analytics."
        },
        "fokus": {
            "id": ["Supply Chain Management & Logistik Cerdas", "Riset Operasi & Simulasi Sistem Kompleks", "Ergonomi & Rekayasa Faktor Manusia", "Manajemen Kualitas Total & Lean Manufacturing"],
            "en": ["Global Supply Chain Management", "Operations Research & Stochastic Simulation", "Ergonomics & Cognitive Work Engineering", "Lean Six Sigma & Quality Engineering"]
        },
        "karir": {
            "id": ["Supply Chain Lead di Korporasi Multinasional", "Management / Operations Consultant (MBB / Big 4)", "Product / Operations Program Manager", "Manufacturing Plant Optimization Lead"],
            "en": ["Supply Chain Planning Lead", "Strategy & Operations Consultant", "Product Operations Manager", "Plant Continuous Improvement Director"]
        }
    },
    {
        "id": "s1-teknik-kimia",
        "kode": "07106",
        "nama": "Teknik Kimia",
        "nama_en": "Chemical Engineering",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik", "fakultas_singkatan": "FT",
        "akreditasi": "Unggul", "akreditasi_skor": "381",
        "akreditasi_internasional": ["ABET", "AUN-QA", "IABEE"],
        "daya_tampung": 90, "dt_snbp": 18, "dt_snbt": 27, "dt_simak": 45,
        "website": "https://chemeng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Terakreditasi ABET, berfokus pada desain reaktor kimia industri, sintesis bioenergi, pemisahan tingkat lanjut, dan teknologi penangkapan karbon (CCUS).",
            "en": "ABET-accredited chemical engineering specializing in industrial reactor design, biofuel synthesis, separation processes, and carbon capture (CCUS)."
        },
        "fokus": {
            "id": ["Perancangan Pabrik Kimia & Simulasi Aspen Hysys", "Termodinamika Rekayasa & Fenomena Perpindahan", "Teknologi Katalisis & Bioenergi", "Penangkapan Karbon (Carbon Capture Storage)"],
            "en": ["Chemical Plant Design & Aspen Simulation", "Thermodynamics & Transport Phenomena", "Biofuel & Green Catalysis Technology", "Carbon Capture, Utilization & Storage (CCUS)"]
        },
        "karir": {
            "id": ["Chemical Process Engineer (Migas / Petrokimia)", "Plant Safety & Commissioning Specialist", "Biofuels & Green Hydrogen Engineer", "Process Simulation Consultant"],
            "en": ["Chemical Process Engineer", "Petrochemical Plant Safety Lead", "Clean Energy & Hydrogen Engineer", "Aspen Hysys Simulation Specialist"]
        }
    },
    {
        "id": "s1-arsitektur",
        "kode": "07107",
        "nama": "Arsitektur",
        "nama_en": "Architecture",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik", "fakultas_singkatan": "FT",
        "akreditasi": "Unggul", "akreditasi_skor": "382",
        "akreditasi_internasional": ["AUN-QA", "IABEE"],
        "daya_tampung": 80, "dt_snbp": 16, "dt_snbt": 24, "dt_simak": 40,
        "website": "https://arch.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.500.000)",
        "deskripsi": {
            "id": "Pendidikan arsitektur terkemuka dengan penekanan pada studio desain komprehensif, arsitektur tropis adaptif, dan keberlanjutan lingkungan perkotaan.",
            "en": "Premier architectural education grounded in rigorous design studios, adaptive tropical design, and environmental sustainability."
        },
        "fokus": {
            "id": ["Studio Perancangan Arsitektur 1-6", "Arsitektur Tropis & Bangunan Hijau (Green Building)", "Teknologi Parametrik & Digital Fabrication", "Sejarah, Teori, dan Kritik Arsitektur"],
            "en": ["Comprehensive Architectural Design Studios", "Tropical Bioclimatic Architecture", "Parametric Design & Digital Fabrication", "Urban Architectural Theory & History"]
        },
        "karir": {
            "id": ["Arsitek Praktik Profesional (IAI)", "Green Building & Sustainable Design Consultant", "Master Urban Masterplanner", "BIM Architectural Modeler"],
            "en": ["Professional Practicing Architect", "Sustainable Green Building Consultant", "Urban Masterplanner", "Parametric BIM Specialist"]
        }
    },

    # =========================================================================
    # 8. FAKULTAS ILMU KOMPUTER (FASILKOM) - Depok
    # =========================================================================
    {
        "id": "s1-ilmu-komputer",
        "kode": "08101",
        "nama": "Ilmu Komputer",
        "nama_en": "Computer Science",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Komputer", "fakultas_singkatan": "FASILKOM",
        "akreditasi": "Unggul", "akreditasi_skor": "384",
        "akreditasi_internasional": ["AUN-QA", "IABEE"],
        "daya_tampung": 140, "dt_snbp": 28, "dt_snbt": 42, "dt_simak": 70,
        "website": "https://cs.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.500.000)",
        "deskripsi": {
            "id": "Pusat rujukan ilmu komputer nasional berfokus pada kecerdasan buatan (Artificial Intelligence), algoritma lanjutan, sistem terdistribusi skala masif, dan keamanan siber.",
            "en": "Nation's premier computer science hub pioneering Artificial Intelligence, advanced algorithms, massive distributed cloud systems, and cybersecurity."
        },
        "fokus": {
            "id": ["Kecerdasan Buatan (AI) & Deep Learning", "Struktur Data & Kompleksitas Algoritma", "Komputasi Awan (Cloud) & Sistem Terdistribusi", "Kriptografi & Keamanan Jaringan Komputer"],
            "en": ["Artificial Intelligence & Deep Learning", "Advanced Algorithms & Data Structures", "Cloud Computing & Distributed Systems", "Applied Cryptography & Cybersecurity"]
        },
        "karir": {
            "id": ["Software Engineer / Tech Lead Tier-1", "AI / Machine Learning Engineer", "Cloud Infrastructure & Distributed Systems Engineer", "Cybersecurity Specialist"],
            "en": ["Software Engineer / Staff Engineer", "AI & Machine Learning Specialist", "Cloud & Infrastructure Engineer", "Information Security Specialist"]
        }
    },
    {
        "id": "s1-sistem-informasi",
        "kode": "08102",
        "nama": "Sistem Informasi",
        "nama_en": "Information Systems",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Komputer", "fakultas_singkatan": "FASILKOM",
        "akreditasi": "Unggul", "akreditasi_skor": "383",
        "akreditasi_internasional": ["AUN-QA", "IABEE"],
        "daya_tampung": 140, "dt_snbp": 28, "dt_snbt": 42, "dt_simak": 70,
        "website": "https://cs.ui.ac.id/si",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.500.000)",
        "deskripsi": {
            "id": "Menggabungkan keunggulan komputasi dengan strategi bisnis modern, tata kelola teknologi enterprise, perancangan produk digital, dan analitika data skala besar.",
            "en": "Synthesizes computing with corporate strategy, enterprise IT governance, digital product management, and big data enterprise analytics."
        },
        "fokus": {
            "id": ["Arsitektur Enterprise & Tata Kelola TI (COBIT)", "Manajemen Produk Digital & UX Research", "Big Data Analytics & Business Intelligence", "Rekayasa Perangkat Lunak Enterprise"],
            "en": ["Enterprise IT Architecture & Governance", "Digital Product Management & UX Design", "Big Data Analytics & Business Intelligence", "Enterprise Software Engineering"]
        },
        "karir": {
            "id": ["Digital Product Manager (PM)", "Enterprise IT Architect / Consultant", "Business Intelligence & Data Analyst", "IT Auditor / Tech Strategy Consultant"],
            "en": ["Digital Product Manager", "Enterprise Solution Architect", "Business Intelligence Analyst", "IT Governance & Audit Consultant"]
        }
    },
    {
        "id": "s2-ilmu-komputer",
        "kode": "08201",
        "nama": "Ilmu Komputer",
        "nama_en": "Master of Computer Science",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Komputer", "fakultas_singkatan": "FASILKOM",
        "akreditasi": "Unggul", "akreditasi_skor": "380",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 60, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 60,
        "website": "https://cs.ui.ac.id",
        "ukt_rentang": "Rp 16.000.000 - Rp 25.000.000 per semester",
        "deskripsi": {
            "id": "Riset lanjutan pemrosesan bahasa alami (NLP), visi komputer (computer vision), sistem operasi terdistribusi, dan quantum computing.",
            "en": "Advanced postgraduate research in Natural Language Processing (NLP), Computer Vision, distributed systems, and quantum informatics."
        },
        "fokus": {
            "id": ["Natural Language Processing (NLP)", "Computer Vision & Visual Intelligence", "Autonomous Systems & Reinforcement Learning", "Advanced Cryptographic Protocols"],
            "en": ["Natural Language Processing", "Computer Vision & Pattern Recognition", "Autonomous Reinforcement Systems", "Advanced Cryptographic Protocols"]
        },
        "karir": {
            "id": ["Research Scientist di AI Lab / Big Tech", "Lead ML Engineer Korporasi", "Dosen & Peneliti Ilmu Komputer", "Chief Technology Officer (CTO) Startup"],
            "en": ["AI Research Scientist", "Staff Machine Learning Engineer", "Computer Science Lecturer / Faculty", "Chief Technology Officer (CTO)"]
        }
    },

    # =========================================================================
    # 9. FAKULTAS HUKUM (FH) - Depok
    # =========================================================================
    {
        "id": "s1-ilmu-hukum",
        "kode": "09101",
        "nama": "Ilmu Hukum",
        "nama_en": "Law (Jurisprudence)",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Hukum", "fakultas_singkatan": "FH",
        "akreditasi": "Unggul", "akreditasi_skor": "385",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 300, "dt_snbp": 60, "dt_snbt": 90, "dt_simak": 150,
        "website": "https://law.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Fakultas hukum paling terkemuka di Indonesia, mendidik calon ahli hukum korporasi, litigasi, tata negara, dan hukum internasional bereputasi tinggi.",
            "en": "Indonesia's apex law faculty, producing distinguished attorneys in corporate transactions, international law, constitutional adjudication, and public policy."
        },
        "fokus": {
            "id": ["Hukum Korporasi, Transaksi Bisnis & Merger", "Hukum Acara Pidana & Perdata Komprehensif", "Hukum Internasional & Perjanjian Bilateral", "Hukum Tata Negara & Peradilan Konstitusi"],
            "en": ["Corporate Law & Cross-Border M&A", "Civil & Criminal Procedural Law", "Public International Law & Treaties", "Constitutional Law & Jurisprudence"]
        },
        "karir": {
            "id": ["Corporate Lawyer / Partner Top Law Firm", "In-House Legal Counsel Korporasi Multinasional", "Hakim / Jaksa Republik Indonesia", "Diplomat Hukum Luar Negeri / Diplomat"],
            "en": ["Corporate Associate / Law Firm Partner", "In-House Legal Counsel", "Judge / Public Prosecutor", "Diplomatic Legal Attache"]
        }
    },
    {
        "id": "s2-kenotariatan",
        "kode": "09201",
        "nama": "Kenotariatan",
        "nama_en": "Master of Notary",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Hukum", "fakultas_singkatan": "FH",
        "akreditasi": "Unggul", "akreditasi_skor": "377",
        "akreditasi_internasional": [],
        "daya_tampung": 80, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 80,
        "website": "https://law.ui.ac.id",
        "ukt_rentang": "Rp 18.000.000 - Rp 27.000.000 per semester",
        "deskripsi": {
            "id": "Pendidikan profesi notaris dan pejabat pembuat akta tanah (PPAT), hukum agraria, serta pembuatan akta otentik perjanjian komersial.",
            "en": "Specialized legal program for prospective civil law notaries, land deed officials (PPAT), agrarian law, and authentic legal deed drafting."
        },
        "fokus": {
            "id": ["Teknik Pembuatan Akta Otentik 1 & 2", "Hukum Agraria & Pendaftaran Tanah Lanjut", "Hukum Perikatan & Jaminan Komersial", "Hukum Waris Perdata & Hukum Perusahaan"],
            "en": ["Authentic Deed Drafting Mechanics", "Advanced Land Title & Agrarian Law", "Commercial Obligations & Securities", "Civil Succession & Corporate Law"]
        },
        "karir": {
            "id": ["Notaris Publik Mandiri", "Pejabat Pembuat Akta Tanah (PPAT)", "Legal Specialist Transaksi Properti & Korporasi", "Konsultan Hukum Pertanahan"],
            "en": ["Licensed Public Notary", "Certified Land Deed Official (PPAT)", "Real Estate & Corporate Legal Specialist", "Agrarian Legal Consultant"]
        }
    },

    # =========================================================================
    # 10. FAKULTAS EKONOMI DAN BISNIS (FEB) - Depok
    # =========================================================================
    {
        "id": "s1-manajemen",
        "kode": "10101",
        "nama": "Manajemen",
        "nama_en": "Management",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ekonomi dan Bisnis", "fakultas_singkatan": "FEB",
        "akreditasi": "Unggul", "akreditasi_skor": "384",
        "akreditasi_internasional": ["AACSB", "AUN-QA"],
        "daya_tampung": 200, "dt_snbp": 40, "dt_snbt": 60, "dt_simak": 100,
        "website": "https://feb.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Terakreditasi AACSB internasional, program manajemen bisnis elit mencetak pemimpin korporasi dengan spesialisasi keuangan, pemasaran strategis, dan operasional global.",
            "en": "AACSB-accredited premier business school preparing future executive leaders across corporate finance, strategic marketing, and global operations."
        },
        "fokus": {
            "id": ["Manajemen Keuangan Korporasi & Investasi", "Pemasaran Strategis & Digital Branding", "Manajemen Operasional & Rantai Pasok", "Kepemimpinan Strategis & Inovasi Bisnis"],
            "en": ["Corporate Finance & Valuation", "Strategic Marketing & Brand Management", "Operations & Service Supply Chain", "Strategic Leadership & Business Innovation"]
        },
        "karir": {
            "id": ["Investment Banker / Equity Research Analyst", "Brand / Marketing Manager Korporasi", "Management Consultant (McKinsey/BCG/Bain)", "Management Trainee (MT) Global FMCG"],
            "en": ["Investment Banking Analyst", "Brand Director / Marketing Lead", "Management Consultant", "Global FMCG Leadership Trainee"]
        }
    },
    {
        "id": "s1-akuntansi",
        "kode": "10102",
        "nama": "Akuntansi",
        "nama_en": "Accounting",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ekonomi dan Bisnis", "fakultas_singkatan": "FEB",
        "akreditasi": "Unggul", "akreditasi_skor": "385",
        "akreditasi_internasional": ["AACSB", "AUN-QA"],
        "daya_tampung": 200, "dt_snbp": 40, "dt_snbt": 60, "dt_simak": 100,
        "website": "https://feb.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Program studi akuntansi peringkat #1 di Indonesia, terakreditasi AACSB, mendidik auditor profesional, analis pelaporan keuangan, dan akuntan pajak korporasi.",
            "en": "Indonesia's top AACSB-accredited accounting degree producing elite financial auditors, tax strategists, and corporate controllers."
        },
        "fokus": {
            "id": ["Pelaporan Keuangan Berstandar IFRS", "Auditing & Asurans Akuntansi Forensik", "Akuntansi Manajemen & Pengendalian Biaya", "Perpajakan Korporasi & Tax Planning"],
            "en": ["IFRS Financial Reporting & Analysis", "Auditing & Forensic Accounting Assurance", "Managerial Cost Accounting & Strategy", "Corporate Taxation & Tax Planning"]
        },
        "karir": {
            "id": ["Auditor di Big 4 Accounting Firms", "Corporate Financial Controller / CFO Track", "Tax Consultant & Transfer Pricing Specialist", "Financial Analyst & Risk Auditor"],
            "en": ["Big 4 Senior Auditor", "Corporate Controller / Finance Director", "Corporate Tax Specialist", "Forensic Accounting Investigator"]
        }
    },
    {
        "id": "s1-ilmu-ekonomi",
        "kode": "10103",
        "nama": "Ilmu Ekonomi",
        "nama_en": "Economics",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ekonomi dan Bisnis", "fakultas_singkatan": "FEB",
        "akreditasi": "Unggul", "akreditasi_skor": "383",
        "akreditasi_internasional": ["AACSB", "AUN-QA"],
        "daya_tampung": 120, "dt_snbp": 24, "dt_snbt": 36, "dt_simak": 60,
        "website": "https://feb.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Menganalisis kebijakan makroekonomi, moneter, perdagangan internasional, dan ekonometrika terapan dengan tradisi intelektual legendaris UI.",
            "en": "Advanced macroeconomic policy analysis, monetary economics, international trade, and applied econometrics with legendary policy traditions."
        },
        "fokus": {
            "id": ["Makroekonomi & Mikroekonomi Lanjutan", "Ekonometrika Terapan & Analisis Data R/Stata", "Ekonomi Moneter & Perbankan Sentral", "Ekonomi Publik & Kebijakan Fiskal"],
            "en": ["Advanced Macro & Microeconomic Theory", "Applied Econometrics & Time-Series Modeling", "Monetary Economics & Central Banking", "Public Finance & Fiscal Policy"]
        },
        "karir": {
            "id": ["Ekonom di Bank Indonesia / Kemenkeu", "Macroeconomic Research Analyst di Sekuritas", "Policy Analyst di Bank Dunia / ADB / IMF", "Dosen & Peneliti Ekonomi LPEM FEB UI"],
            "en": ["Central Bank (BI) / Finance Ministry Economist", "Macroeconomic Research Strategist", "World Bank / IMF Policy Analyst", "Think Tank Economic Researcher"]
        }
    },
    {
        "id": "s1-bisnis-islam",
        "kode": "10104",
        "nama": "Bisnis Islam",
        "nama_en": "Islamic Business",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ekonomi dan Bisnis", "fakultas_singkatan": "FEB",
        "akreditasi": "Unggul", "akreditasi_skor": "377",
        "akreditasi_internasional": ["AACSB"],
        "daya_tampung": 60, "dt_snbp": 12, "dt_snbt": 18, "dt_simak": 30,
        "website": "https://feb.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Mengintegrasikan prinsip syariah dengan manajemen bisnis modern, perbankan syariah, pasar modal sukuk, dan tata kelola industri halal.",
            "en": "Synthesizes Islamic jurisprudence (fiqh muamalah) with modern business management, Islamic banking, sukuk markets, and halal industries."
        },
        "fokus": {
            "id": ["Fiqih Muamalah & Etika Bisnis Islam", "Manajemen Perbankan & Asuransi Syariah", "Pasar Modal Syariah & Investasi Sukuk", "Manajemen Rantai Pasok Industri Halal"],
            "en": ["Islamic Commercial Jurisprudence", "Islamic Banking & Takaful Management", "Sharia Capital Markets & Sukuk", "Halal Industry Supply Chain Logistics"]
        },
        "karir": {
            "id": ["Sharia Banking & Finance Specialist", "Sukuk & Islamic Fund Portfolio Manager", "Halal Industry Business Developer", "Sharia Compliance Auditor"],
            "en": ["Islamic Banking Officer", "Sharia Asset & Sukuk Fund Manager", "Halal Business Development Lead", "Sharia Compliance Assurance Specialist"]
        }
    },

    # =========================================================================
    # 11. FAKULTAS PSIKOLOGI (FPsi) - Depok
    # =========================================================================
    {
        "id": "s1-psikologi",
        "kode": "11101",
        "nama": "Psikologi",
        "nama_en": "Psychology",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Psikologi", "fakultas_singkatan": "FPsi",
        "akreditasi": "Unggul", "akreditasi_skor": "384",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 200, "dt_snbp": 40, "dt_snbt": 60, "dt_simak": 100,
        "website": "https://psikologi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Pusat pendidikan psikologi terdepan di Indonesia, mempelajari perilaku kognitif, psikologi industri organisasi, kesehatan mental klinis, dan psikometri.",
            "en": "Indonesia's premier psychology faculty examining cognitive neuroscience, organizational psychology, clinical mental wellbeing, and psychometrics."
        },
        "fokus": {
            "id": ["Psikologi Perkembangan & Kognitif", "Psikologi Industri & Organisasi (PIO)", "Psikometri & Konstruksi Alat Ukur Psikologis", "Psikologi Klinis & Konseling Kesehatan Mental"],
            "en": ["Cognitive & Developmental Psychology", "Industrial & Organizational Psychology (I/O)", "Psychometrics & Behavioral Assessment Design", "Clinical Psychology & Mental Wellbeing"]
        },
        "karir": {
            "id": ["People & Culture / HR Lead di Tech & FMCG", "UX Researcher & Cognitive Behavioral Specialist", "Kandidat Psikolog Klinis / Asisten Psikolog", "Konsultan Manajemen Talenta & Assessment"],
            "en": ["Head of HR / Talent Development Lead", "User Experience (UX) Researcher", "Clinical Psychology Associate", "Psychometric Assessment Consultant"]
        }
    },

    # =========================================================================
    # 12. FAKULTAS ILMU SOSIAL DAN ILMU POLITIK (FISIP) - Depok
    # =========================================================================
    {
        "id": "s1-ilmu-komunikasi",
        "kode": "12101",
        "nama": "Ilmu Komunikasi",
        "nama_en": "Communication Studies",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Sosial dan Ilmu Politik", "fakultas_singkatan": "FISIP",
        "akreditasi": "Unggul", "akreditasi_skor": "385",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 130, "dt_snbp": 26, "dt_snbt": 39, "dt_simak": 65,
        "website": "https://fisip.ui.ac.id/komunikasi",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Salah satu jurusan paling bergengsi dan ketat di rumpun humaniora, mempelajari komunikasi korporat, media digital, jurnalisme investigasi, dan periklanan.",
            "en": "Hyper-selective communications degree covering strategic corporate PR, multimedia journalism, digital advertising, and public narratives."
        },
        "fokus": {
            "id": ["Hubungan Masyarakat (Public Relations) Strategis", "Jurnalisme Multimedia & Data", "Komunikasi Pemasaran & Periklanan Kreatif", "Kajian Media Baru & Budaya Digital"],
            "en": ["Strategic Public Relations & Reputation", "Multimedia & Data Journalism", "Marketing Communications & Advertising", "Digital Culture & New Media Analysis"]
        },
        "karir": {
            "id": ["Corporate Communications Director", "Media Strategist / Digital Creative Director", "Jurnalis Investigasi / Editor Media", "Brand Reputation & Crisis Consultant"],
            "en": ["Corporate Communications Director", "Media Strategist / Campaign Lead", "Investigative Journalist / Editor", "Public Relations & Crisis Strategist"]
        }
    },
    {
        "id": "s1-hubungan-internasional",
        "kode": "12102",
        "nama": "Ilmu Hubungan Internasional",
        "nama_en": "International Relations",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Sosial dan Ilmu Politik", "fakultas_singkatan": "FISIP",
        "akreditasi": "Unggul", "akreditasi_skor": "384",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 75, "dt_snbp": 15, "dt_snbt": 22, "dt_simak": 38,
        "website": "https://fisip.ui.ac.id/hi",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Mempelajari diplomasi multilateral, geopolitik global, keamanan transnasional, ekonomi politik internasional, dan negosiasi perdamaian.",
            "en": "Study of multilateral diplomacy, global geopolitics, transnational security, international political economy, and international statecraft."
        },
        "fokus": {
            "id": ["Diplomasi & Negosiasi Hubungan Antar-Negara", "Ekonomi Politik Internasional & Perdagangan", "Keamanan Global & Terorisme Transnasional", "Studi Kawasan Asia Tenggara & Kawasan Pasifik"],
            "en": ["Multilateral Diplomacy & Treaty Negotiations", "International Political Economy", "Global Security & Non-Traditional Threats", "Regionalism & Geopolitics"]
        },
        "karir": {
            "id": ["Diplomat Kementerian Luar Negeri (Kemenlu)", "International Policy Officer di PBB / ASEAN", "Global Risk Intelligence Analyst", "Foreign Affairs Journalist / Think Tank Fellow"],
            "en": ["Career Foreign Service Diplomat", "International Officer at UN / ASEAN", "Geopolitical Risk Analyst", "Foreign Policy Think Tank Analyst"]
        }
    },
    {
        "id": "s1-kriminologi",
        "kode": "12103",
        "nama": "Kriminologi",
        "nama_en": "Criminology",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Sosial dan Ilmu Politik", "fakultas_singkatan": "FISIP",
        "akreditasi": "Unggul", "akreditasi_skor": "379",
        "akreditasi_internasional": [],
        "daya_tampung": 75, "dt_snbp": 15, "dt_snbt": 22, "dt_simak": 38,
        "website": "https://fisip.ui.ac.id/kriminologi",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.500.000)",
        "deskripsi": {
            "id": "Satu-satunya program studi kriminologi tingkat sarjana tertua di universitas negeri di Indonesia, mengkaji perilaku kejahatan, psikologi forensik, dan keamanan siber.",
            "en": "Indonesia's premier undergraduate criminology program analyzing criminal sociology, forensic psychology, victimology, and cybercrime defense."
        },
        "fokus": {
            "id": ["Sosiologi Perilaku Kriminal & Viktimologi", "Kejahatan Kerah Putih & Korupsi Finansial", "Investigasi Forensik & Rekonstruksi TKP", "Kejahatan Siber (Cybercrime) & Intelijen Kriminal"],
            "en": ["Sociology of Crime & Victimology", "White Collar Crime & Financial Fraud", "Forensic Investigation & Profiling", "Cybercrime & Intelligence Analysis"]
        },
        "karir": {
            "id": ["Analis Intelijen Kriminal (BIN / Polri / BNN)", "Fraud & Financial Crime Investigator di Perbankan", "Corporate Security Risk Consultant", "Peneliti Kebijakan Pemasyarakatan & HAM"],
            "en": ["Intelligence & Criminal Analyst", "Financial Crime & Anti-Fraud Investigator", "Corporate Security Risk Manager", "Penal Reform & Human Rights Researcher"]
        }
    },

    # =========================================================================
    # 13. FAKULTAS ILMU ADMINISTRASI (FIA) - Depok
    # =========================================================================
    {
        "id": "s1-ilmu-administrasi-fiskal",
        "kode": "13101",
        "nama": "Ilmu Administrasi Fiskal",
        "nama_en": "Fiscal / Taxation Administration",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Administrasi", "fakultas_singkatan": "FIA",
        "akreditasi": "Unggul", "akreditasi_skor": "382",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 90, "dt_snbp": 18, "dt_snbt": 27, "dt_simak": 45,
        "website": "https://fia.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Program studi perpajakan paling prestisius di Indonesia, mendalami hukum pajak, audit perpajakan, transfer pricing, dan kebijakan fiskal negara.",
            "en": "Indonesia's top taxation administration degree covering tax jurisprudence, corporate tax planning, international transfer pricing, and national fiscal policy."
        },
        "fokus": {
            "id": ["Hukum & Kebijakan Perpajakan Nasional", "Perencanaan Pajak Korporasi (Corporate Tax Planning)", "Perpajakan Internasional & Transfer Pricing", "Audit, Sengketa, & Pengadilan Pajak"],
            "en": ["National Tax Policy & Administration", "Corporate Strategic Tax Planning", "International Tax & Transfer Pricing", "Tax Auditing & Dispute Litigation"]
        },
        "karir": {
            "id": ["Tax Consultant di Big 4 & Kantor Pajak", "Corporate Tax Manager di Perusahaan Terbuka", "Analis Kebijakan Pajak di Ditjen Pajak / BKF", "Transfer Pricing Specialist"],
            "en": ["Tax Advisory Consultant (Big 4)", "Corporate Head of Tax", "Directorate General of Taxes Policy Officer", "International Transfer Pricing Manager"]
        }
    },
    {
        "id": "s1-ilmu-administrasi-niaga",
        "kode": "13102",
        "nama": "Ilmu Administrasi Niaga",
        "nama_en": "Business Administration",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Administrasi", "fakultas_singkatan": "FIA",
        "akreditasi": "Unggul", "akreditasi_skor": "379",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 90, "dt_snbp": 18, "dt_snbt": 27, "dt_simak": 45,
        "website": "https://fia.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Membekali mahasiswa dengan keahlian tata kelola perusahaan modern, kewirausahaan korporasi, merger dan akuisisi, dan strategi eksekutif.",
            "en": "Equips students with modern corporate governance, corporate venturing, M&A organizational integration, and executive business development."
        },
        "fokus": {
            "id": ["Tata Kelola Perusahaan (Corporate Governance)", "Strategi Pertumbuhan Bisnis & Kewirausahaan", "Manajemen Risiko Usaha & Regulasi Komersial", "Analitika Bisnis & Pengambilan Keputusan"],
            "en": ["Corporate Governance & Compliance", "Business Scaling & Enterprise Venture", "Enterprise Risk & Commercial Policy", "Business Analytics & Strategic Decisions"]
        },
        "karir": {
            "id": ["Business Development Director", "Corporate Governance & Compliance Specialist", "Management Consultant", "Strategic Partnership Lead"],
            "en": ["Business Development Lead", "Corporate Governance Officer", "Commercial Strategy Consultant", "Enterprise Account Director"]
        }
    },

    # =========================================================================
    # 14. FAKULTAS ILMU PENGETAHUAN BUDAYA (FIB) - Depok
    # =========================================================================
    {
        "id": "s1-sastra-inggris",
        "kode": "14101",
        "nama": "Sastra Inggris",
        "nama_en": "English Language and Literature",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya", "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul", "akreditasi_skor": "380",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 60, "dt_snbp": 12, "dt_snbt": 18, "dt_simak": 30,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Kajian mendalam linguistik terapan bahasa Inggris, sastra dan kanon dunia, analisis wacana kritis, serta penerjemahan teks multibudaya.",
            "en": "In-depth study of applied English linguistics, global literature canons, critical discourse analysis, and intercultural translation."
        },
        "fokus": {
            "id": ["Linguistik Bahasa Inggris & Analisis Wacana", "Kritik Sastra & Kajian Budaya Anglophone", "Penerjemahan Teks Hukum & Sastra", "Komunikasi Antarbudaya Internasional"],
            "en": ["English Linguistics & Discourse Analysis", "Literary Criticism & Anglophone Studies", "Legal & Literary Cross-Translation", "Intercultural Communication"]
        },
        "karir": {
            "id": ["Editor & Penerjemah Dokumen Internasional", "Diplomat / Protokol Kedutaan Besar", "Content Strategist & Copywriter Global", "Pengajar Bahasa Inggris Perguruan Tinggi"],
            "en": ["Professional Translator & Editor", "Embassy Cultural / Protocol Officer", "Global Content Strategist", "English Lecturer / Linguist"]
        }
    },
    {
        "id": "s1-sastra-jepang",
        "kode": "14102",
        "nama": "Sastra Jepang",
        "nama_en": "Japanese Studies",
        "jenjang": "S1", "kategori": "Sarjana", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya", "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul", "akreditasi_skor": "377",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 50, "dt_snbp": 10, "dt_snbt": 15, "dt_simak": 25,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Mempelajari tata bahasa Jepang tingkat mahir, sastra klasik dan kontemporer Jepang, budaya bisnis Jepang, dan hubungan bilateral Indonesia-Jepang.",
            "en": "Advanced Japanese grammar and linguistics, classic and modern Japanese literature, corporate business manners, and bilateral relations."
        },
        "fokus": {
            "id": ["Gramatika Bahasa Jepang Lanjutan (N1/N2)", "Kajian Sastra & Budaya Jepang Kontemporer", "Penerjemahan Simultan Bahasa Jepang", "Etika & Budaya Bisnis Korporasi Jepang"],
            "en": ["Advanced Japanese Grammar (JLPT N1)", "Contemporary Japanese Society & Media", "Simultaneous Japanese Translation", "Japanese Corporate Culture & Relations"]
        },
        "karir": {
            "id": ["Interpreter / Translator Perusahaan Jepang (Jawa/Tokyo)", "Bilateral Relations Specialist", "Japanese Business Coordinator", "Dosen Studi Jepang"],
            "en": ["Japanese Corporate Translator & Interpreter", "Bilateral Trade & Cultural Officer", "Japanese Enterprise Coordinator", "Japanese Studies Lecturer"]
        }
    },

    # =========================================================================
    # 15. PROGRAM PENDIDIKAN VOKASI (SEKOLAH VOKASI) - Depok
    # =========================================================================
    {
        "id": "d4-bisnis-kreatif",
        "kode": "15101",
        "nama": "Bisnis Kreatif",
        "nama_en": "Creative Business (Applied Bachelor)",
        "jenjang": "D4", "kategori": "Sarjana Terapan", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi", "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul", "akreditasi_skor": "374",
        "akreditasi_internasional": [],
        "daya_tampung": 120, "dt_snbp": 24, "dt_snbt": 36, "dt_simak": 60,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Sarjana Terapan terfavorit di Vokasi UI, membekali mahasiswa dengan keahlian praktis merancang usaha rintisan (startup), manajemen kekayaan intelektual (IP), dan industri hiburan.",
            "en": "Applied Bachelor degree equipping students with practical skills in startup ventures, intellectual property monetization, and creative entertainment production."
        },
        "fokus": {
            "id": ["Desain Model Bisnis & Pitching Startup", "Manajemen Kekayaan Intelektual (IP) & Lisensi", "Pemasaran Digital & Konten Kreatif", "Manajemen Event Skala Besar & Hiburan"],
            "en": ["Startup Business Modeling & Pitching", "Intellectual Property Rights & Licensing", "Digital Performance Marketing", "Entertainment & Mega-Event Management"]
        },
        "karir": {
            "id": ["Creative Entrepreneur / Startup Founder", "Brand Activation & Creative Producer", "IP Commercialization Specialist", "Digital Marketing Operations Lead"],
            "en": ["Creative Startup Founder", "Brand Activation Producer", "IP Licensing Specialist", "Digital Growth Marketing Lead"]
        }
    },
    {
        "id": "d4-produksi-media",
        "kode": "15102",
        "nama": "Produksi Media",
        "nama_en": "Media Production (Applied Bachelor)",
        "jenjang": "D4", "kategori": "Sarjana Terapan", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi", "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul", "akreditasi_skor": "373",
        "akreditasi_internasional": [],
        "daya_tampung": 100, "dt_snbp": 20, "dt_snbt": 30, "dt_simak": 50,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Mendidik produser konten visual dan multimedia yang menguasai penyutradaraan video, editing pascaproduksi, siaran multi-platform, dan desain suara.",
            "en": "Trains visual content and multimedia producers mastering video direction, post-production CGI, multi-platform streaming, and sound engineering."
        },
        "fokus": {
            "id": ["Penyutradaraan & Tata Kamera Sinematik", "Editing Pascaproduksi & Motion Graphics", "Produksi Siaran Streaming & Podcast", "Manajemen Produksi Media Digital"],
            "en": ["Directing & Cinematography", "Post-Production Editing & VFX", "Streaming Broadcast & Audio Engineering", "Digital Production Studio Management"]
        },
        "karir": {
            "id": ["Executive Media Producer", "Video Director / Visual Content Creator", "Post-Production Supervisor", "Broadcasting Operations Director"],
            "en": ["Executive Media Producer", "Director / Commercial Filmmaker", "Post-Production Lead", "Broadcast Program Director"]
        }
    },
    {
        "id": "d4-fisioterapi",
        "kode": "15103",
        "nama": "Fisioterapi",
        "nama_en": "Physiotherapy (Applied Bachelor)",
        "jenjang": "D4", "kategori": "Sarjana Terapan", "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi", "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul", "akreditasi_skor": "372",
        "akreditasi_internasional": [],
        "daya_tampung": 80, "dt_snbp": 16, "dt_snbt": 24, "dt_simak": 40,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.500.000)",
        "deskripsi": {
            "id": "Membekali praktisi fisioterapi dengan penguasaan rehabilitasi muskuloskeletal, neuromuskular, fisioterapi olahraga atlet profesional, dan terapi manual.",
            "en": "Prepares clinical physiotherapists in musculoskeletal rehabilitation, neuromuscular recovery, elite athletic sports conditioning, and manual therapy."
        },
        "fokus": {
            "id": ["Fisioterapi Muskuloskeletal & Cedera Tulang", "Fisioterapi Olahraga & Atletik Kebugaran", "Fisioterapi Neurologis (Stroke & Syaraf)", "Terapi Latihan & Elektroterapi Klinis"],
            "en": ["Musculoskeletal & Orthopedic Physiotherapy", "Sports Conditioning & Athletic Recovery", "Neurological Rehabilitation", "Therapeutic Exercise & Modalities"]
        },
        "karir": {
            "id": ["Fisioterapis Rumah Sakit & Klinik Mandiri", "Fisioterapis Tim Olahraga / Klub Atlet", "Rehabilitation Center Specialist", "Ergonomics & Physical Health Consultant"],
            "en": ["Hospital / Clinic Clinical Physiotherapist", "Sports Team Physiotherapist", "Rehabilitation Specialist", "Physical Ergonomics Consultant"]
        }
    },
    {
        "id": "d3-administrasi-perpajakan",
        "kode": "15201",
        "nama": "Administrasi Perpajakan",
        "nama_en": "Tax Administration (Diploma 3)",
        "jenjang": "D3", "kategori": "Diploma 3", "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi", "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul", "akreditasi_skor": "375",
        "akreditasi_internasional": [],
        "daya_tampung": 90, "dt_snbp": 18, "dt_snbt": 27, "dt_simak": 45,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Pendidikan diploma vokasi perpajakan yang siap kerja, menguasai pengisian SPT e-Filing, rekonsiliasi fiskal, tata cara pemotongan PPh & PPN, dan pembukuan pajak.",
            "en": "Work-ready vocational tax diploma specializing in e-Filing SPT compliance, fiscal reconciliations, VAT/Income tax withholding, and tax accounting."
        },
        "fokus": {
            "id": ["Pengisian SPT Tahunan & Masa (e-Filing/e-Billing)", "Pemotongan & Pemungutan PPh dan PPN", "Akuntansi Pajak Berbasis Komputer (e-SPT)", "Pemeriksaan & Tata Cara Banding Pajak"],
            "en": ["Tax Return Filing (e-Filing / e-Billing)", "Income Tax & VAT Withholding Mechanics", "Computerized Tax Accounting Systems", "Tax Audit & Compliance Review"]
        },
        "karir": {
            "id": ["Tax Staff / Officer Korporasi", "Junior Tax Consultant", "Account Representative Assistant di KPP Pajak", "Payroll & Tax Specialist"],
            "en": ["Corporate Tax Officer", "Junior Tax Consultant", "Tax Office Compliance Assistant", "Payroll & Tax Operations Specialist"]
        }
    },

    # =========================================================================
    # 16. SEKOLAH KAJIAN STRATEJIK DAN GLOBAL (SKSG) & SIL - Salemba
    # =========================================================================
    {
        "id": "s2-kajian-terorisme",
        "kode": "16201",
        "nama": "Kajian Terorisme",
        "nama_en": "Terrorism Studies",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Multidisiplin",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Sekolah Kajian Stratejik dan Global", "fakultas_singkatan": "SKSG",
        "akreditasi": "Unggul", "akreditasi_skor": "374",
        "akreditasi_internasional": [],
        "daya_tampung": 35, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 35,
        "website": "https://sksg.ui.ac.id",
        "ukt_rentang": "Rp 15.000.000 - Rp 24.000.000 per semester",
        "deskripsi": {
            "id": "Program pascasarjana spesifik analisis dinamika radikalisme, deradikalisasi, intelijen strategis kontraterorisme, dan keamanan nasional.",
            "en": "Interdisciplinary master program analyzing radicalism dynamics, deradicalization protocols, counterterrorism intelligence, and state security."
        },
        "fokus": {
            "id": ["Ideologi Terorisme & Pola Radikalisasi", "Intelijen Strategis & Analisis Ancaman Siber", "Strategi Deradikalisasi & Rekonsiliasi Sosial", "Hukum Nasional & Internasional Kontraterorisme"],
            "en": ["Terrorist Ideology & Radicalization Pathways", "Strategic Intelligence & Threat Assessment", "Deradicalization & Reintegration Programs", "National & International Counterterrorism Law"]
        },
        "karir": {
            "id": ["Analis Kontraterorisme di BNPT / BIN / Densus 88", "Security Intelligence Analyst Lembaga Multilateral", "Peneliti Keamanan Strategis Nasional", "Konsultan Manajemen Krisis Keamanan"],
            "en": ["Counterterrorism Analyst (BNPT / Intelligence)", "Multilateral Security Risk Specialist", "National Strategic Security Researcher", "Corporate Crisis & Threat Advisor"]
        }
    },
    {
        "id": "s2-ilmu-lingkungan",
        "kode": "17201",
        "nama": "Ilmu Lingkungan",
        "nama_en": "Environmental Science",
        "jenjang": "S2", "kategori": "Magister", "rumpun": "Multidisiplin",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Sekolah Ilmu Lingkungan", "fakultas_singkatan": "SIL",
        "akreditasi": "Unggul", "akreditasi_skor": "376",
        "akreditasi_internasional": ["AUN-QA"],
        "daya_tampung": 45, "dt_snbp": 0, "dt_snbt": 0, "dt_simak": 45,
        "website": "https://sil.ui.ac.id",
        "ukt_rentang": "Rp 15.000.000 - Rp 23.000.000 per semester",
        "deskripsi": {
            "id": "Mengkaji kebijakan transisi energi bersih, penilaian dampak lingkungan (AMDAL), mitigasi perubahan iklim, dan pengelolaan sumber daya alam berkelanjutan.",
            "en": "Examines clean energy transition policies, environmental impact assessments (EIA), climate change resilience, and sustainable resource management."
        },
        "fokus": {
            "id": ["Kebijakan Mitigasi Perubahan Iklim & Nilai Ekonomi Karbon", "Penyusunan AMDAL & Audit Lingkungan Lanjut", "Ekologi Lanskap & Keanekaragaman Hayati", "Tata Kelola Sumber Daya Alam & SDGs"],
            "en": ["Climate Policy & Carbon Pricing Mechanisms", "Advanced EIA (AMDAL) & Environmental Auditing", "Landscape Ecology & Biodiversity Stewardship", "Natural Resource Governance & Sustainable Development"]
        },
        "karir": {
            "id": ["Sustainability / ESG Lead di Korporasi", "Lead Assessor AMDAL & Environmental Auditor", "Policy Analyst di Kementerian LHK / Bappenas", "Climate Project Developer di Lembaga Internasional"],
            "en": ["Corporate ESG & Sustainability Director", "Certified Environmental Auditor", "Environment Ministry Policy Specialist", "Carbon Project & Climate Analyst"]
        }
    }
,
    {
        "id": "s1-teknik-lingkungan",
        "kode": "07108",
        "nama": "Teknik Lingkungan",
        "nama_en": "Environmental Engineering",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik",
        "fakultas_singkatan": "FT",
        "akreditasi": "Unggul",
        "akreditasi_skor": "379",
        "akreditasi_internasional": [
            "AUN-QA",
            "IABEE"
        ],
        "daya_tampung": 75,
        "dt_snbp": 15,
        "dt_snbt": 22,
        "dt_simak": 38,
        "website": "https://environmental.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Rekayasa pengolahan air bersih, instalasi pengolahan air limbah (IPAL), remediasi tanah tercemar, dan pengelolaan persampahan perkotaan.",
            "en": "Water purification engineering, industrial wastewater treatment (WWTP), soil remediation, and municipal solid waste management."
        },
        "fokus": {
            "id": [
                "Pengolahan Air Minum & Air Limbah Industri",
                "Pengendalian Pencemaran Udara & Kebisingan",
                "Remediasi Lahan & Limbah B3",
                "Manajemen Persampahan Terpadu & Circular Economy"
            ],
            "en": [
                "Drinking Water & Industrial Wastewater Treatment",
                "Air Pollution & Noise Engineering",
                "Hazardous Waste (B3) & Soil Remediation",
                "Integrated Solid Waste & Circular Economy"
            ]
        },
        "karir": {
            "id": [
                "Environmental Engineer di Korporasi Migas/Manufaktur",
                "Water Treatment Plant Design Engineer",
                "Konsultan Pengendalian Pencemaran Lingkungan",
                "Auditor Lingkungan & AMDAL"
            ],
            "en": [
                "Corporate Environmental Engineer",
                "Wastewater Treatment Design Engineer",
                "Pollution Control Consultant",
                "Environmental Impact Auditor"
            ]
        }
    },
    {
        "id": "s1-teknik-perkapalan",
        "kode": "07109",
        "nama": "Teknik Perkapalan",
        "nama_en": "Naval Architecture and Marine Engineering",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik",
        "fakultas_singkatan": "FT",
        "akreditasi": "Unggul",
        "akreditasi_skor": "374",
        "akreditasi_internasional": [
            "IABEE"
        ],
        "daya_tampung": 65,
        "dt_snbp": 13,
        "dt_snbt": 19,
        "dt_simak": 33,
        "website": "https://naval.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Perancangan lambung kapal, hidrodinamika kelautan, sistem permesinan kapal, dan logistik maritim nusantara.",
            "en": "Ship hull design, marine hydrodynamics, marine propulsion machinery, and archipelago maritime logistics."
        },
        "fokus": {
            "id": [
                "Hidrodinamika Kapal & Hambatan Fluida",
                "Desain Struktur & Konstruksi Lambung Kapal",
                "Sistem Permesinan & Propulsi Kelautan",
                "Manajemen Galangan & Logistik Maritim"
            ],
            "en": [
                "Marine Hydrodynamics & Resistance",
                "Ship Structural Hull Design",
                "Marine Propulsion & Piping Systems",
                "Shipyard Operations & Marine Logistics"
            ]
        },
        "karir": {
            "id": [
                "Naval Architect / Ship Designer",
                "Marine Surveyor di Biro Klasifikasi Indonesia (BKI) / Lloyd's",
                "Superintendent Armada Pelayaran",
                "Shipyard Production Manager"
            ],
            "en": [
                "Naval Architect / Marine Designer",
                "Marine Classification Surveyor",
                "Fleet Operations Superintendent",
                "Shipyard Construction Manager"
            ]
        }
    },
    {
        "id": "s1-teknik-metalurgi-material",
        "kode": "07110",
        "nama": "Teknik Metalurgi dan Material",
        "nama_en": "Metallurgical and Materials Engineering",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik",
        "fakultas_singkatan": "FT",
        "akreditasi": "Unggul",
        "akreditasi_skor": "378",
        "akreditasi_internasional": [
            "AUN-QA",
            "IABEE"
        ],
        "daya_tampung": 90,
        "dt_snbp": 18,
        "dt_snbt": 27,
        "dt_simak": 45,
        "website": "https://metal.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Pengolahan mineral logam, rekayasa korosi, material baterai energi listrik, paduan canggih, dan komposit kedirgantaraan.",
            "en": "Mineral processing metallurgy, corrosion science, battery energy materials, superalloys, and aerospace composites."
        },
        "fokus": {
            "id": [
                "Ekstraksi & Pengolahan Mineral Logam",
                "Pengendalian Korosi & Degradasi Material",
                "Material Baterai EV & Sel Surya",
                "Komposit Canggih & Metalurgi Pengelasan"
            ],
            "en": [
                "Mineral Extraction & Smelting Metallurgy",
                "Corrosion Control & Failure Analysis",
                "Battery Materials & Advanced Polymers",
                "Advanced Composites & Welding Metallurgy"
            ]
        },
        "karir": {
            "id": [
                "Materials & Corrosion Engineer di Industri Migas",
                "Smelter & Metallurgy Processing Engineer",
                "Battery Materials R&D Scientist",
                "Failure Analysis Investigator"
            ],
            "en": [
                "Corrosion & Materials Engineer",
                "Smelter Plant Metallurgist",
                "Battery Cell Materials Scientist",
                "Metallurgical Failure Investigator"
            ]
        }
    },
    {
        "id": "s1-teknik-biomedis",
        "kode": "07111",
        "nama": "Teknik Biomedis",
        "nama_en": "Biomedical Engineering",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik",
        "fakultas_singkatan": "FT",
        "akreditasi": "Unggul",
        "akreditasi_skor": "377",
        "akreditasi_internasional": [
            "IABEE"
        ],
        "daya_tampung": 60,
        "dt_snbp": 12,
        "dt_snbt": 18,
        "dt_simak": 30,
        "website": "https://bme.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.500.000)",
        "deskripsi": {
            "id": "Pengembangan alat kesehatan cerdas, pemrosesan sinyal biologis (ECG/EEG), biomaterial implan tubuh, dan biomekanika rehabilitasi.",
            "en": "Medical instrumentation design, biosignal processing, biocompatible surgical implants, and biomechanical rehabilitation systems."
        },
        "fokus": {
            "id": [
                "Instrumentasi Alat Kesehatan & Sensor Biomedik",
                "Pengolahan Citra Medis (MRI/CT Scan)",
                "Biomaterial Implan & Rekayasa Jaringan",
                "Biomekanika Gerak & Robotika Medis"
            ],
            "en": [
                "Medical Device Instrumentation & Sensors",
                "Medical Image Processing & AI Diagnostics",
                "Biocompatible Implants & Tissue Scaffolds",
                "Clinical Biomechanics & Medical Robotics"
            ]
        },
        "karir": {
            "id": [
                "Biomedical Equipment Engineer Rumah Sakit",
                "Medical Device R&D Specialist",
                "Regulatory Affairs Alat Kesehatan",
                "Clinical Application Specialist (Siemens/GE)"
            ],
            "en": [
                "Clinical Hospital Biomedical Engineer",
                "Medical Device R&D Engineer",
                "Healthcare Regulatory Specialist",
                "Diagnostic Medical Imaging Specialist"
            ]
        }
    },
    {
        "id": "s1-arsitektur-interior",
        "kode": "07112",
        "nama": "Arsitektur Interior",
        "nama_en": "Interior Architecture",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik",
        "fakultas_singkatan": "FT",
        "akreditasi": "Unggul",
        "akreditasi_skor": "376",
        "akreditasi_internasional": [
            "IABEE"
        ],
        "daya_tampung": 45,
        "dt_snbp": 9,
        "dt_snbt": 13,
        "dt_simak": 23,
        "website": "https://arch.eng.ui.ac.id/interior",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.500.000)",
        "deskripsi": {
            "id": "Spesialisasi perancangan ruang dalam arsitektural adaptif, pencahayaan dan akustik ruang, tata material interior, dan psikologi spasial.",
            "en": "Adaptive spatial interior design, architectural acoustics, lighting engineering, material finishing, and environmental spatial psychology."
        },
        "fokus": {
            "id": [
                "Studio Perancangan Interior Arsitektural",
                "Akustik Ruang & Rekayasa Pencahayaan",
                "Material Interior Berkelanjutan & Furnitur",
                "Teknologi Spasial & Komputasi Desain"
            ],
            "en": [
                "Architectural Interior Design Studios",
                "Spatial Acoustics & Architectural Lighting",
                "Sustainable Interior Materials & Joinery",
                "Computational Spatial Design"
            ]
        },
        "karir": {
            "id": [
                "Interior Architect / Spatial Designer",
                "Lighting & Acoustic Consultant",
                "Commercial Space Planning Strategist",
                "Exhibition & Hospitality Interior Lead"
            ],
            "en": [
                "Professional Interior Architect",
                "Architectural Lighting Consultant",
                "Corporate Workplace Spatial Strategist",
                "Hospitality Interior Lead"
            ]
        }
    },
    {
        "id": "s1-teknologi-bioproses",
        "kode": "07113",
        "nama": "Teknologi Bioproses",
        "nama_en": "Bioprocess Engineering",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Teknik",
        "fakultas_singkatan": "FT",
        "akreditasi": "Unggul",
        "akreditasi_skor": "378",
        "akreditasi_internasional": [
            "AUN-QA",
            "IABEE"
        ],
        "daya_tampung": 65,
        "dt_snbp": 13,
        "dt_snbt": 19,
        "dt_simak": 33,
        "website": "https://bioprocess.eng.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 16.000.000)",
        "deskripsi": {
            "id": "Penerapan rekayasa kimia pada sistem biologis untuk memproduksi biofarmasi, enzim industri, bioplastik, dan biofuel berkelanjutan.",
            "en": "Chemical engineering applied to biological systems to produce biopharmaceuticals, industrial enzymes, biodegradable plastics, and biofuels."
        },
        "fokus": {
            "id": [
                "Teknologi Bioreaktor & Fermentasi Lanjut",
                "Hilirisasi Pemurnian Produk Hayati (Downstream)",
                "Rekayasa Enzim & Mikroba Industri",
                "Bahan Bakar Hayati (Biofuel) & Biopolimer"
            ],
            "en": [
                "Advanced Bioreactor Design & Fermentation",
                "Downstream Bioseparations & Purification",
                "Industrial Enzyme Kinetics",
                "Biofuel & Biopolymer Engineering"
            ]
        },
        "karir": {
            "id": [
                "Bioprocess Engineer di Industri Vaksin/Biofarmasi",
                "Fermentation Plant Operations Manager",
                "R&D Bioteknologi Industri Pangan",
                "Biochemical Downstream Specialist"
            ],
            "en": [
                "Biopharmaceutical Process Engineer",
                "Industrial Fermentation Plant Lead",
                "Food Biotech R&D Engineer",
                "Downstream Bioprocess Specialist"
            ]
        }
    },
    {
        "id": "s1-geologi",
        "kode": "06108",
        "nama": "Geologi",
        "nama_en": "Geology",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Saintek",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Matematika dan Ilmu Pengetahuan Alam",
        "fakultas_singkatan": "FMIPA",
        "akreditasi": "Unggul",
        "akreditasi_skor": "370",
        "akreditasi_internasional": [],
        "daya_tampung": 60,
        "dt_snbp": 12,
        "dt_snbt": 18,
        "dt_simak": 30,
        "website": "https://sci.ui.ac.id/geologi",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Eksplorasi struktur lapisan batuan bumi, sedimentologi, hidrogeologi air tanah, dan analisis kestabilan geologi teknik.",
            "en": "Structural geology, sedimentology, basin analysis, hydrogeology, and geotechnical engineering stability assessment."
        },
        "fokus": {
            "id": [
                "Geologi Struktur & Tektonika Lempeng",
                "Petrologi Batuan & Mineralogi Optik",
                "Hidrogeologi & Air Tanah",
                "Geologi Tata Lingkungan & Longsor"
            ],
            "en": [
                "Structural Geology & Tectonics",
                "Petrology & Optical Mineralogy",
                "Hydrogeology & Groundwater Resources",
                "Engineering Geology & Geohazards"
            ]
        },
        "karir": {
            "id": [
                "Exploration Geologist (Tambang & Migas)",
                "Geotechnical Engineering Specialist",
                "Hydrogeologist Konsultan Air Bawah Tanah",
                "Mitigasi Bencana Geologi di PVMBG"
            ],
            "en": [
                "Mining & Petroleum Exploration Geologist",
                "Engineering Geologist",
                "Hydrogeological Consultant",
                "Geological Hazard Assessor"
            ]
        }
    },
    {
        "id": "s1-ilmu-ekonomi-islam",
        "kode": "10105",
        "nama": "Ilmu Ekonomi Islam",
        "nama_en": "Islamic Economics",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ekonomi dan Bisnis",
        "fakultas_singkatan": "FEB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "379",
        "akreditasi_internasional": [
            "AACSB"
        ],
        "daya_tampung": 60,
        "dt_snbp": 12,
        "dt_snbt": 18,
        "dt_simak": 30,
        "website": "https://feb.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Analisis makro-moneter Islam, kebijakan fiskal berbasis zakat dan wakaf, serta teori keadilan distributif ekonomi syariah.",
            "en": "Islamic macroeconomic theory, social finance policy (zakat, waqf), and sharia distributive justice economics."
        },
        "fokus": {
            "id": [
                "Teori Ekonomi Mikro & Makro Syariah",
                "Keuangan Sosial Islam (Zakat, Infaq, Wakaf)",
                "Moneter & Kebijakan Perbankan Syariah",
                "Ekonometrika Keuangan Islam"
            ],
            "en": [
                "Islamic Micro & Macroeconomic Theory",
                "Islamic Social Finance (Zakat & Waqf)",
                "Islamic Monetary & Central Bank Policy",
                "Islamic Econometric Modeling"
            ]
        },
        "karir": {
            "id": [
                "Analis Kebijakan Ekonomi Syariah di Bank Indonesia / KNEKS",
                "Islamic Social Finance Manager (BAZNAS / BWI)",
                "Sharia Banking Economist",
                "Peneliti Ekonomi Islam"
            ],
            "en": [
                "Islamic Finance Policy Officer",
                "Waqf & Zakat Fund Portfolio Lead",
                "Islamic Banking Macroeconomist",
                "Islamic Economic Researcher"
            ]
        }
    },
    {
        "id": "s2-magister-manajemen",
        "kode": "10201",
        "nama": "Magister Manajemen",
        "nama_en": "Master of Management (MM UI)",
        "jenjang": "S2",
        "kategori": "Magister",
        "rumpun": "Soshum",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Fakultas Ekonomi dan Bisnis",
        "fakultas_singkatan": "FEB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "386",
        "akreditasi_internasional": [
            "AACSB",
            "AMBA"
        ],
        "daya_tampung": 200,
        "dt_snbp": 0,
        "dt_snbt": 0,
        "dt_simak": 200,
        "website": "https://mm.feb.ui.ac.id",
        "ukt_rentang": "Rp 25.000.000 - Rp 38.000.000 per semester",
        "deskripsi": {
            "id": "Program MBA/MM terkemuka di Indonesia, mencetak eksekutif puncak dengan kurikulum kepemimpinan strategis, private equity, dan transformasi digital.",
            "en": "Flagship Indonesian MBA program developing C-suite executives in strategic leadership, private equity, and enterprise digital transformation."
        },
        "fokus": {
            "id": [
                "Strategic Executive Leadership",
                "Corporate Finance & Mergers Acquisitions",
                "Digital Marketing & Brand Equity",
                "Operations Management & Digital Strategy"
            ],
            "en": [
                "Strategic Executive Leadership",
                "Corporate Finance & Mergers Acquisitions",
                "Digital Marketing & Brand Equity",
                "Operations Management & Digital Strategy"
            ]
        },
        "karir": {
            "id": [
                "Chief Executive Officer / C-Level Executive",
                "Managing Director / Private Equity Partner",
                "Senior Management Consultant",
                "Corporate Strategic Business Lead"
            ],
            "en": [
                "C-Suite Corporate Executive (CEO / COO / CFO)",
                "Private Equity Investment Director",
                "Senior Strategy Consultant",
                "Enterprise Transformation Leader"
            ]
        }
    },
    {
        "id": "s2-magister-akuntansi",
        "kode": "10202",
        "nama": "Magister Akuntansi",
        "nama_en": "Master of Accounting (MAKSI UI)",
        "jenjang": "S2",
        "kategori": "Magister",
        "rumpun": "Soshum",
        "lokasi": "Kampus Salemba (Jakarta Pusat)",
        "fakultas": "Fakultas Ekonomi dan Bisnis",
        "fakultas_singkatan": "FEB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "382",
        "akreditasi_internasional": [
            "AACSB"
        ],
        "daya_tampung": 100,
        "dt_snbp": 0,
        "dt_snbt": 0,
        "dt_simak": 100,
        "website": "https://maksi.feb.ui.ac.id",
        "ukt_rentang": "Rp 20.000.000 - Rp 30.000.000 per semester",
        "deskripsi": {
            "id": "Studi pascasarjana tata kelola pelaporan keuangan, forensik fraud audit, manajemen risiko perusahaan, dan akuntansi keberlanjutan (ESG reporting).",
            "en": "Postgraduate financial reporting governance, forensic fraud auditing, corporate risk management, and ESG sustainability accounting."
        },
        "fokus": {
            "id": [
                "Forensic Accounting & Fraud Examination",
                "Enterprise Risk Management (ERM)",
                "Sustainability & ESG Financial Reporting",
                "Advanced Corporate Tax Strategy"
            ],
            "en": [
                "Forensic Accounting & Fraud Examination",
                "Enterprise Risk Management (ERM)",
                "Sustainability & ESG Financial Reporting",
                "Advanced Corporate Tax Strategy"
            ]
        },
        "karir": {
            "id": [
                "Chief Audit Executive (CAE)",
                "Partner Forensic Audit di Kantor Akuntan Publik",
                "Head of Corporate Risk & Compliance",
                "Chief Financial Officer (CFO)"
            ],
            "en": [
                "Chief Audit Executive",
                "Forensic Audit Partner",
                "Corporate Risk & Compliance Director",
                "Chief Financial Officer"
            ]
        }
    },
    {
        "id": "s2-magister-ilmu-hukum",
        "kode": "09202",
        "nama": "Magister Ilmu Hukum",
        "nama_en": "Master of Laws (LL.M)",
        "jenjang": "S2",
        "kategori": "Magister",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Hukum",
        "fakultas_singkatan": "FH",
        "akreditasi": "Unggul",
        "akreditasi_skor": "384",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 120,
        "dt_snbp": 0,
        "dt_snbt": 0,
        "dt_simak": 120,
        "website": "https://law.ui.ac.id",
        "ukt_rentang": "Rp 18.000.000 - Rp 28.000.000 per semester",
        "deskripsi": {
            "id": "Program magister hukum prestisius dengan konsentrasi hukum ekonomi, hukum pidana, tata negara, hak asasi manusia, dan hukum maritim.",
            "en": "Prestigious Master of Laws focusing on business law, criminal jurisprudence, constitutional adjudication, human rights, and maritime law."
        },
        "fokus": {
            "id": [
                "Hukum Transaksi Bisnis Internasional",
                "Sistem Peradilan Pidana & Kebijakan Kriminal",
                "Hukum Tata Negara & Uji Materiil Mahkamah",
                "Hukum Persaingan Usaha & Anti-Monopoli"
            ],
            "en": [
                "International Commercial Transactions Law",
                "Criminal Justice System Policy",
                "Constitutional Adjudication Jurisprudence",
                "Antitrust & Competition Law"
            ]
        },
        "karir": {
            "id": [
                "Senior Legal Counsel Korporasi",
                "Mitra Senior (Senior Partner) Law Firm",
                "Tenaga Ahli Hukum DPR / Mahkamah Konstitusi",
                "Dosen Pascasarjana Ilmu Hukum"
            ],
            "en": [
                "Senior Corporate Legal Counsel",
                "Law Firm Senior Partner",
                "Parliamentary Legal Counsel",
                "Law Professor / Academician"
            ]
        }
    },
    {
        "id": "s1-arkeologi",
        "kode": "14103",
        "nama": "Arkeologi",
        "nama_en": "Archaeology",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "374",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 45,
        "dt_snbp": 9,
        "dt_snbt": 14,
        "dt_simak": 22,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Ekskavasi artefak purbakala, pelestarian cagar budaya maritim, analisis epigrafi prasasti, dan manajemen museum warisan budaya dunia.",
            "en": "Excavation of ancient artifacts, maritime heritage conservation, epigraphic inscription analysis, and World Heritage museum curation."
        },
        "fokus": {
            "id": [
                "Metodologi Ekskavasi & Survei Lapangan",
                "Arkeologi Bawah Air & Maritim",
                "Epigrafi & Paleografi Nusantara",
                "Manajemen Warisan Budaya & Kurasi Museum"
            ],
            "en": [
                "Excavation Methodology & Field Surveys",
                "Maritime & Underwater Archaeology",
                "Nusantara Epigraphy & Inscriptions",
                "Cultural Heritage & Museum Curation"
            ]
        },
        "karir": {
            "id": [
                "Arkeolog Peneliti di Balai Pelestarian Cagar Budaya",
                "Kurator Museum Nasional / Internasional",
                "Heritage Cultural Resource Manager (UNESCO)",
                "Konsultan Cagar Budaya Proyek Infrastruktur"
            ],
            "en": [
                "Archaeological Field Researcher",
                "Museum Curator",
                "UNESCO Heritage Resource Officer",
                "Heritage Environmental Impact Consultant"
            ]
        }
    },
    {
        "id": "s1-ilmu-sejarah",
        "kode": "14104",
        "nama": "Ilmu Sejarah",
        "nama_en": "History",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "373",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 45,
        "dt_snbp": 9,
        "dt_snbt": 14,
        "dt_simak": 22,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Historiografi kritis, analisis arsip kolonial dan nasional, sejarah maritim dan ekonomi Asia Tenggara, serta dinamika peradaban dunia.",
            "en": "Critical historiography, colonial archive interpretation, Southeast Asian maritime history, and world civilizational dynamics."
        },
        "fokus": {
            "id": [
                "Historiografi & Kritik Sumber Arsip",
                "Sejarah Maritim & Jalur Rempah Nusantara",
                "Sejarah Politik & Diplomasi Indonesia Modern",
                "Sejarah Ekonomi & Perdagangan Kolonial"
            ],
            "en": [
                "Historiography & Archival Hermeneutics",
                "Maritime History & Spice Route",
                "Modern Indonesian Political History",
                "Colonial Economic History"
            ]
        },
        "karir": {
            "id": [
                "Sejarawan & Peneliti Arsip Nasional (ANRI)",
                "Analis Kebijakan Sejarah & Kebudayaan Kemendikbud",
                "Penulis Dokumenter & Jurnalis Budaya",
                "Kurator Arsip Bersejarah"
            ],
            "en": [
                "Historian & Archival Researcher",
                "Culture & History Policy Analyst",
                "Documentary Writer & Cultural Producer",
                "Historical Records Curator"
            ]
        }
    },
    {
        "id": "s1-ilmu-perpustakaan",
        "kode": "14105",
        "nama": "Ilmu Perpustakaan",
        "nama_en": "Library and Information Science",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "378",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 65,
        "dt_snbp": 13,
        "dt_snbt": 19,
        "dt_simak": 33,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Manajemen informasi digital, arsitektur metadata, repositori data institusi, temu kembali informasi (information retrieval), dan kurasi data.",
            "en": "Digital information architecture, metadata curation, institutional data repositories, and information retrieval systems."
        },
        "fokus": {
            "id": [
                "Arsitektur Informasi & Desain Metadata",
                "Sistem Temu Kembali Informasi (Search Systems)",
                "Preservasi & Digitalisasi Arsip Digital",
                "Manajemen Pengetahuan Organisasi (Knowledge Management)"
            ],
            "en": [
                "Information Architecture & Metadata Schema",
                "Information Retrieval Systems",
                "Digital Preservation & Archiving",
                "Corporate Knowledge Management"
            ]
        },
        "karir": {
            "id": [
                "Knowledge Management Lead di Korporasi",
                "Data & Information Curator",
                "Pustakawan Digital Lembaga Riset",
                "Information Architect / UX Content Strategist"
            ],
            "en": [
                "Enterprise Knowledge Manager",
                "Digital Asset & Data Curator",
                "Research Library Director",
                "Information Architect"
            ]
        }
    },
    {
        "id": "s1-ilmu-filsafat",
        "kode": "14106",
        "nama": "Ilmu Filsafat",
        "nama_en": "Philosophy",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "375",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 45,
        "dt_snbp": 9,
        "dt_snbt": 14,
        "dt_simak": 22,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Mengasah penalaran kritis logis tingkat tinggi, etika teknologi kecerdasan buatan (AI ethics), filsafat hukum, dan pemikiran politik kritis.",
            "en": "Rigorous logical reasoning, ethics of emerging artificial intelligence (AI ethics), legal philosophy, and political philosophical theory."
        },
        "fokus": {
            "id": [
                "Logika Formal & Penalaran Kritis",
                "Etika Terapan & Etika Kecerdasan Buatan (AI Ethics)",
                "Epistemologi & Filsafat Ilmu Pengetahuan",
                "Filsafat Politik & Teori Keadilan"
            ],
            "en": [
                "Formal Logic & Critical Analysis",
                "Applied Ethics & AI Governance",
                "Epistemology & Philosophy of Science",
                "Political Philosophy & Social Justice"
            ]
        },
        "karir": {
            "id": [
                "Ethics & AI Governance Specialist di Big Tech",
                "Strategic Policy Analyst",
                "Penulis Opini & Jurnalis Investigasi",
                "Dosen Filsafat & Peneliti Sosial"
            ],
            "en": [
                "AI Ethics & Governance Specialist",
                "Public Policy Strategist",
                "Editorial Columnist & Essayist",
                "Philosophy Lecturer & Researcher"
            ]
        }
    },
    {
        "id": "s1-sastra-indonesia",
        "kode": "14107",
        "nama": "Sastra Indonesia",
        "nama_en": "Indonesian Language and Literature",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "377",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 50,
        "dt_snbp": 10,
        "dt_snbt": 15,
        "dt_simak": 25,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Linguistik teoretis bahasa Indonesia, stilistika sastra modern dan klasik, leksikografi penyusunan kamus, dan penyuntingan naskah profesional.",
            "en": "Theoretical Indonesian linguistics, modern and classical literary stylistics, lexicography, and professional publishing editorial practice."
        },
        "fokus": {
            "id": [
                "Tata Bahasa & Sintaksis Bahasa Indonesia Baku",
                "Kajian Sastra Indonesia Modern & Pujangga Baru",
                "Leksikografi & Korpus Kebahasaan",
                "Penyuntingan Naskah Penerbitan Buku"
            ],
            "en": [
                "Indonesian Syntax & Morphology",
                "Modern Indonesian Literature & Canons",
                "Corpus Linguistics & Lexicography",
                "Book Publishing Editorial Practice"
            ]
        },
        "karir": {
            "id": [
                "Editor Kepala Penerbitan Buku",
                "Computational Linguist / AI NLP Language Specialist",
                "Ahli Bahasa Forensik Kepolisian / Kejaksaan",
                "Penulis Naskah Kreatif (Screenwriter)"
            ],
            "en": [
                "Publishing Editor-in-Chief",
                "Computational Linguist for NLP",
                "Forensic Linguistics Expert Witness",
                "Creative Scriptwriter & Dramaturge"
            ]
        }
    },
    {
        "id": "s1-sastra-arab",
        "kode": "14108",
        "nama": "Sastra Arab",
        "nama_en": "Arabic Studies",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "375",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 50,
        "dt_snbp": 10,
        "dt_snbt": 15,
        "dt_simak": 25,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Linguistik bahasa Arab standar modern (Fusha), filologi manuskrip Timur Tengah, diplomasi kawasan Arab, dan penerjemahan simultan.",
            "en": "Modern Standard Arabic linguistics (Fusha), Middle Eastern manuscript philology, Arab regional diplomacy, and simultaneous translation."
        },
        "fokus": {
            "id": [
                "Nahwu & Sharaf Tingkat Lanjut",
                "Kesusastraan Arab Klasik & Kontemporer",
                "Filologi & Digitalisasi Manuskrip Islam",
                "Diplomasi & Hubungan Timur Tengah"
            ],
            "en": [
                "Advanced Arabic Syntax (Nahw & Sharaf)",
                "Classical & Modern Arabic Literature",
                "Philology of Middle Eastern Manuscripts",
                "Middle Eastern Diplomatic Affairs"
            ]
        },
        "karir": {
            "id": [
                "Penerjemah Bahasa Arab Kedutaan Besar / Diplomat",
                "Peneliti Filologi Manuskrip Kuno",
                "Spesialis Komunikasi Bisnis Timur Tengah",
                "Pengajar Bahasa Arab Perguruan Tinggi"
            ],
            "en": [
                "Arabic Embassy Translator / Diplomatic Staff",
                "Ancient Manuscript Philologist",
                "Middle East Business Liaison",
                "Arabic Language Lecturer"
            ]
        }
    },
    {
        "id": "s1-sastra-cina",
        "kode": "14109",
        "nama": "Sastra Cina",
        "nama_en": "Chinese Language and Culture",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "376",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 50,
        "dt_snbp": 10,
        "dt_snbt": 15,
        "dt_simak": 25,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Penguasaan bahasa Mandarin tingkat mahir (HSK 5-6), kajian peradaban dan ekonomi Tiongkok kontemporer, dan penerjemahan bisnis bilateral.",
            "en": "Advanced Mandarin Chinese proficiency (HSK 5-6), contemporary Chinese economic and civilizational studies, and bilateral business translation."
        },
        "fokus": {
            "id": [
                "Karakter Hanzi & Tata Bahasa Mandarin Lanjut",
                "Kajian Masyarakat & Ekonomi Tiongkok Kontemporer",
                "Penerjemahan Dokumen Bisnis & Kontrak Mandarin",
                "Sejarah & Filsafat Konfusianisme Klasik"
            ],
            "en": [
                "Hanzi Characters & Advanced Mandarin Syntax",
                "Contemporary Chinese Society & Political Economy",
                "Business Contract Chinese Translation",
                "Classical Chinese Philosophy & History"
            ]
        },
        "karir": {
            "id": [
                "Bilingual Chinese-Indonesian Corporate Liaison",
                "Penerjemah Simultan Pertemuan Bilateral",
                "Investasi & Trade Specialist China-ASEAN",
                "Diplomat / Konsulat Jenderal"
            ],
            "en": [
                "Bilingual Chinese Corporate Liaison",
                "Simultaneous Conference Interpreter",
                "China-ASEAN Trade & Investment Specialist",
                "Foreign Service Diplomat"
            ]
        }
    },
    {
        "id": "s1-sastra-perancis",
        "kode": "14110",
        "nama": "Sastra Perancis",
        "nama_en": "French Language and Literature",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "374",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 45,
        "dt_snbp": 9,
        "dt_snbt": 14,
        "dt_simak": 22,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Kemahiran bahasa Perancis tingkat tinggi (DELF/DALF B2-C1), sastra Frankofon dunia, diplomasi budaya Eropa, dan penerjemahan internasional.",
            "en": "High proficiency in French language (DELF/DALF), global Francophone literature, European cultural diplomacy, and international translation."
        },
        "fokus": {
            "id": [
                "Gramatika Bahasa Perancis Mahir (DELF B2/DALF C1)",
                "Kesusastraan & Filsafat Pencerahan Perancis",
                "Kajian Dunia Frankofon (Afrika & Karibia)",
                "Penerjemahan Teks Diplomasi & Hukum"
            ],
            "en": [
                "Advanced French Grammar & Stylistics",
                "French Enlightenment Literature & Philosophy",
                "Francophone Regional Studies",
                "Diplomatic & Legal Translation"
            ]
        },
        "karir": {
            "id": [
                "Atase Kebudayaan / Kedutaan Besar Perancis & Frankofon",
                "Penerjemah Tersumpah Bahasa Perancis",
                "Tourism & Luxury Brand Communication Lead",
                "International Organization Liaison Officer"
            ],
            "en": [
                "French Embassy Cultural Officer",
                "Certified French Sworn Translator",
                "Luxury Brand Cultural Director",
                "International Organization Officer"
            ]
        }
    },
    {
        "id": "s1-sastra-jerman",
        "kode": "14111",
        "nama": "Sastra Jerman",
        "nama_en": "German Language and Literature",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "373",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 45,
        "dt_snbp": 9,
        "dt_snbt": 14,
        "dt_simak": 22,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Penguasaan bahasa Jerman standar (Goethe-Zertifikat B2/C1), sastra Jermanik, sejarah kawasan Uni Eropa, dan hubungan kerja sama teknologi Jerman-Indonesia.",
            "en": "Standard German proficiency (Goethe-Zertifikat), Germanic literature, European Union socio-politics, and German-Indonesian bilateral cooperation."
        },
        "fokus": {
            "id": [
                "Kemahiran Bahasa Jerman Terapan (B2/C1)",
                "Kesusastraan Jerman Klasik & Modern",
                "Sosial Budaya & Politik Uni Eropa Kontemporer",
                "Penerjemahan Dokumen Teknik & Bisnis Jerman"
            ],
            "en": [
                "Applied German Language Proficiency",
                "German Classic & Modern Literature",
                "Contemporary German & EU Socio-Politics",
                "Technical & Business Translation"
            ]
        },
        "karir": {
            "id": [
                "German Corporate Liaison di Perusahaan Jerman",
                "Penerjemah Dokumen Kerjasama Jerman (DAAD/GIZ)",
                "Diplomat Urusan Eropa",
                "Pengajar Bahasa Jerman"
            ],
            "en": [
                "German Corporate Affairs Officer",
                "DAAD / GIZ Bilateral Project Officer",
                "European Diplomatic Specialist",
                "German Language Educator"
            ]
        }
    },
    {
        "id": "s1-sastra-rusia",
        "kode": "14112",
        "nama": "Sastra Rusia",
        "nama_en": "Russian Language and Literature",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Pengetahuan Budaya",
        "fakultas_singkatan": "FIB",
        "akreditasi": "Unggul",
        "akreditasi_skor": "371",
        "akreditasi_internasional": [],
        "daya_tampung": 40,
        "dt_snbp": 8,
        "dt_snbt": 12,
        "dt_simak": 20,
        "website": "https://fib.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.000.000)",
        "deskripsi": {
            "id": "Satu-satunya program studi sastra Rusia di universitas negeri di Jabodetabek, mempelajari alfabet Kiril, sastra klasik Tolstoy & Dostoevsky, dan geopolitik Eurasia.",
            "en": "The only Russian studies program in greater Jakarta, teaching Cyrillic linguistics, classic Russian literature, and Eurasian geopolitical dynamics."
        },
        "fokus": {
            "id": [
                "Morfologi & Fonologi Bahasa Rusia",
                "Sastra Klasik Rusia (Dostoevsky, Tolstoy, Pushkin)",
                "Kajian Sejarah Uni Soviet & Kawasan Eurasia",
                "Penerjemahan Bahasa Rusia-Indonesia"
            ],
            "en": [
                "Russian Morphology & Phonetics",
                "Classic Russian Literature Masterpieces",
                "Soviet & Eurasian Regional Dynamics",
                "Russian-Indonesian Translation"
            ]
        },
        "karir": {
            "id": [
                "Diplomat & Konsulat Kawasan Eropa Timur / Rusia",
                "Penerjemah Dokumen Bilateral Pertahanan & Energi",
                "Analis Intelijen Kawasan Eurasia",
                "Jurnalis Hubungan Internasional"
            ],
            "en": [
                "Eastern European / Russian Diplomatic Officer",
                "Defense & Energy Bilateral Translator",
                "Eurasian Geopolitical Analyst",
                "Foreign Desk International Journalist"
            ]
        }
    },
    {
        "id": "s1-ilmu-politik",
        "kode": "12104",
        "nama": "Ilmu Politik",
        "nama_en": "Political Science",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Sosial dan Ilmu Politik",
        "fakultas_singkatan": "FISIP",
        "akreditasi": "Unggul",
        "akreditasi_skor": "383",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 90,
        "dt_snbp": 18,
        "dt_snbt": 27,
        "dt_simak": 45,
        "website": "https://fisip.ui.ac.id/politik",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.500.000)",
        "deskripsi": {
            "id": "Menganalisis sistem politik kepartaian, perilaku pemilih pemilu, dinamika kekuasaan parlemen, serta teori demokrasi deliberatif modern.",
            "en": "Analyzes electoral party systems, voter behavioral polling, parliamentary power dynamics, and modern deliberative democratic governance."
        },
        "fokus": {
            "id": [
                "Sistem Pemilu & Perilaku Memilih",
                "Partai Politik & Dinamika Parlemen",
                "Teori Politik Kontemporer & Demokrasi",
                "Kebijakan Publik & Gerakan Sosial"
            ],
            "en": [
                "Electoral Systems & Voting Behavior",
                "Political Parties & Legislative Process",
                "Contemporary Democratic Theory",
                "Public Policy & Social Mobilization"
            ]
        },
        "karir": {
            "id": [
                "Konsultan Politik & Peneliti Lembaga Survei",
                "Staf Ahli Parlemen / DPR RI",
                "Policy Researcher Think Tank Kebijakan (CSIS)",
                "Jurnalis Politik Senior"
            ],
            "en": [
                "Political Campaign & Polling Consultant",
                "Parliamentary Legislative Aide",
                "Think Tank Policy Researcher",
                "Senior Political Journalist"
            ]
        }
    },
    {
        "id": "s1-sosiologi",
        "kode": "12105",
        "nama": "Sosiologi",
        "nama_en": "Sociology",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Sosial dan Ilmu Politik",
        "fakultas_singkatan": "FISIP",
        "akreditasi": "Unggul",
        "akreditasi_skor": "380",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 75,
        "dt_snbp": 15,
        "dt_snbt": 22,
        "dt_simak": 38,
        "website": "https://fisip.ui.ac.id/sosiologi",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.000.000)",
        "deskripsi": {
            "id": "Kajian struktur sosial kemasyarakatan, stratifikasi kelas, konflik dan resolusi komunal, serta transformasi masyarakat digital.",
            "en": "Examines societal class structures, inequality, communal conflict resolution, and digital social transformation."
        },
        "fokus": {
            "id": [
                "Teori Sosiologi Klasik & Postmodern",
                "Metodologi Riset Sosial Kuantitatif & Kualitatif",
                "Sosiologi Perkotaan & Ketimpangan Spasial",
                "Sosiologi Digital & Interaksi Komunitas Virtual"
            ],
            "en": [
                "Classical & Postmodern Sociological Theory",
                "Quantitative & Qualitative Field Methods",
                "Urban Sociology & Spatial Disparity",
                "Digital Sociology & Online Communities"
            ]
        },
        "karir": {
            "id": [
                "Social Research Specialist",
                "Community Development Lead di Industri Tambang/Migas",
                "CSR & Social Impact Consultant",
                "Analis Isu Sosial Bappenas"
            ],
            "en": [
                "Social Research Lead",
                "Community Development Director",
                "Corporate Social Responsibility (CSR) Specialist",
                "Social Impact Assessment Officer"
            ]
        }
    },
    {
        "id": "s1-antropologi-sosial",
        "kode": "12106",
        "nama": "Antropologi Sosial",
        "nama_en": "Social Anthropology",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Sosial dan Ilmu Politik",
        "fakultas_singkatan": "FISIP",
        "akreditasi": "Unggul",
        "akreditasi_skor": "377",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 60,
        "dt_snbp": 12,
        "dt_snbt": 18,
        "dt_simak": 30,
        "website": "https://fisip.ui.ac.id/antropologi",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.000.000)",
        "deskripsi": {
            "id": "Etnografi mendalam keanekaragaman suku bangsa nusantara, antropologi ragawi dan visual, sistem kekerabatan, dan kearifan lokal masyarakat adat.",
            "en": "In-depth ethnography of Indonesian indigenous cultures, visual anthropology, kinship systems, and traditional ecological knowledge."
        },
        "fokus": {
            "id": [
                "Metode Etnografi & Observasi Partisipatoris",
                "Antropologi Pembangunan & Hak Masyarakat Adat",
                "Antropologi Visual & Dokumenter Etnografis",
                "Ekologi Budaya & Adaptasi Tradisional"
            ],
            "en": [
                "Ethnographic Fieldwork & Participant Observation",
                "Development Anthropology & Indigenous Rights",
                "Visual & Documentary Anthropology",
                "Cultural Ecology & Traditional Knowledge"
            ]
        },
        "karir": {
            "id": [
                "Etnografer & Fieldwork Researcher",
                "Pemberdayaan Masyarakat Adat (NGO/Lembaga Adat)",
                "User Ethnographer di Tech Company",
                "Peneliti Kebudayaan Tradisional BRIN"
            ],
            "en": [
                "Ethnographic Field Researcher",
                "Indigenous Community Rights Specialist",
                "Tech User Experience (UX) Ethnographer",
                "Cultural Anthropologist"
            ]
        }
    },
    {
        "id": "s1-kesejahteraan-sosial",
        "kode": "12107",
        "nama": "Ilmu Kesejahteraan Sosial",
        "nama_en": "Social Welfare / Social Work",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Sosial dan Ilmu Politik",
        "fakultas_singkatan": "FISIP",
        "akreditasi": "Unggul",
        "akreditasi_skor": "378",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 75,
        "dt_snbp": 15,
        "dt_snbt": 22,
        "dt_simak": 38,
        "website": "https://fisip.ui.ac.id/kesos",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.000.000)",
        "deskripsi": {
            "id": "Perancangan program bantuan sosial nasional, intervensi pekerja sosial klinis, penanggulangan kemiskinan, dan perlindungan anak serta lansia.",
            "en": "Social safety net design, clinical social work intervention, poverty alleviation strategies, and child and elder welfare protection."
        },
        "fokus": {
            "id": [
                "Intervensi Praktik Pekerjaan Sosial Klinis",
                "Kebijakan & Perencanaan Perlindungan Sosial",
                "Manajemen Organisasi Nirlaba (NGO/Yayasan)",
                "Rehabilitasi Sosial & Perlindungan Kelompok Rentan"
            ],
            "en": [
                "Clinical Social Work Intervention",
                "Social Protection & Welfare Policy Design",
                "Non-Profit Organization Management",
                "Social Rehabilitation of Vulnerable Groups"
            ]
        },
        "karir": {
            "id": [
                "Pekerja Sosial Profesional (Social Worker)",
                "Program Director di NGO / Yayasan Kemanusiaan",
                "Analis Kebijakan Kemiskinan Kementerian Sosial",
                "CSR Social Welfare Officer"
            ],
            "en": [
                "Licensed Clinical Social Worker",
                "Humanitarian NGO Program Director",
                "Social Welfare Policy Officer",
                "Corporate CSR Social Welfare Specialist"
            ]
        }
    },
    {
        "id": "s1-administrasi-negara",
        "kode": "13103",
        "nama": "Ilmu Administrasi Negara",
        "nama_en": "Public Administration",
        "jenjang": "S1",
        "kategori": "Sarjana",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Fakultas Ilmu Administrasi",
        "fakultas_singkatan": "FIA",
        "akreditasi": "Unggul",
        "akreditasi_skor": "383",
        "akreditasi_internasional": [
            "AUN-QA"
        ],
        "daya_tampung": 90,
        "dt_snbp": 18,
        "dt_snbt": 27,
        "dt_simak": 45,
        "website": "https://fia.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 15.000.000)",
        "deskripsi": {
            "id": "Mempelajari perumusan kebijakan publik nasional, reformasi birokrasi, digitalisasi layanan pemerintahan (e-Government), dan tata kelola anggaran publik.",
            "en": "Public policy formulation, bureaucratic reform, e-Government digital public services, and public financial accountability."
        },
        "fokus": {
            "id": [
                "Analisis & Evaluasi Kebijakan Publik",
                "Manajemen Pelayanan Publik & e-Government",
                "Reformasi Birokrasi & Kelembagaan Negara",
                "Penganggaran & Akuntabilitas Sektor Publik"
            ],
            "en": [
                "Public Policy Analysis & Evaluation",
                "Public Service Innovation & e-Governance",
                "Bureaucratic Reform & State Administration",
                "Public Sector Budgeting & Governance"
            ]
        },
        "karir": {
            "id": [
                "Analis Kebijakan Publik (Kemenpan-RB / Bappenas)",
                "Konsultan Tata Kelola Pemerintahan",
                "Aparatur Sipil Negara / Birokrat Karir",
                "Program Manager di Lembaga PBB"
            ],
            "en": [
                "Public Policy Analyst",
                "Public Sector Governance Consultant",
                "Civil Service Administrative Lead",
                "International Development Officer"
            ]
        }
    },
    {
        "id": "d4-manajemen-rekord-dan-arsip",
        "kode": "15104",
        "nama": "Manajemen Rekord dan Arsip",
        "nama_en": "Record and Archive Management (Applied Bachelor)",
        "jenjang": "D4",
        "kategori": "Sarjana Terapan",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi",
        "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul",
        "akreditasi_skor": "372",
        "akreditasi_internasional": [],
        "daya_tampung": 80,
        "dt_snbp": 16,
        "dt_snbt": 24,
        "dt_simak": 40,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.500.000)",
        "deskripsi": {
            "id": "Pengelolaan arsip digital korporasi (electronic records management), kepatuhan audit data hukum, dan preservasi dokumen sejarah berharga.",
            "en": "Corporate electronic records management (EDRMS), legal data audit compliance, and historical archival preservation."
        },
        "fokus": {
            "id": [
                "Electronic Document & Records Management Systems (EDRMS)",
                "Kepatuhan Regulasi & Audit Berkas Korporasi",
                "Preservasi & Restorasi Dokumen Fisik/Digital",
                "Manajemen Arsip Rahasia Negara & Industri"
            ],
            "en": [
                "Enterprise Records Management (EDRMS)",
                "Legal Archival Compliance & Audit",
                "Digital Document Preservation & Restorations",
                "Classified & Corporate Records Management"
            ]
        },
        "karir": {
            "id": [
                "Corporate Records Manager di Perbankan / BUMN",
                "Arsiparis Ahli di Lembaga Negara (ANRI)",
                "Information Compliance & Governance Officer",
                "Digital Archivist"
            ],
            "en": [
                "Corporate Records & Compliance Lead",
                "Senior Archivist at National Archives",
                "Data Governance & Archival Auditor",
                "Digital Archivist"
            ]
        }
    },
    {
        "id": "d4-bisnis-pariwisata",
        "kode": "15105",
        "nama": "Manajemen Bisnis Pariwisata",
        "nama_en": "Tourism Business Management (Applied Bachelor)",
        "jenjang": "D4",
        "kategori": "Sarjana Terapan",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi",
        "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul",
        "akreditasi_skor": "371",
        "akreditasi_internasional": [],
        "daya_tampung": 80,
        "dt_snbp": 16,
        "dt_snbt": 24,
        "dt_simak": 40,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.500.000)",
        "deskripsi": {
            "id": "Perencanaan destinasi pariwisata berkelanjutan, manajemen MICE (Meeting, Incentive, Convention, Exhibition), dan bisnis perhotelan kelas dunia.",
            "en": "Sustainable destination masterplanning, MICE industry operations, and luxury international hospitality asset management."
        },
        "fokus": {
            "id": [
                "Manajemen Industri MICE & Mega-Events",
                "Perencanaan Destinasi Ekowisata Berkelanjutan",
                "Manajemen Operasional Perhotelan & Resort",
                "Pemasaran Digital & E-Tourism"
            ],
            "en": [
                "MICE & Event Management",
                "Sustainable Ecotourism Destination Planning",
                "Hospitality Operations & Resort Management",
                "Digital Travel & E-Tourism Marketing"
            ]
        },
        "karir": {
            "id": [
                "MICE & Mega-Events Project Director",
                "Tourism Destination Development Consultant",
                "Hotel & Resort Operations Manager",
                "Travel Tech Product & Partnership Specialist"
            ],
            "en": [
                "MICE Convention Project Director",
                "Destination Development Consultant",
                "Hospitality Asset Operations Manager",
                "Travel Tech Partnership Lead"
            ]
        }
    },
    {
        "id": "d4-terapi-okupasi",
        "kode": "15106",
        "nama": "Terapi Okupasi",
        "nama_en": "Occupational Therapy (Applied Bachelor)",
        "jenjang": "D4",
        "kategori": "Sarjana Terapan",
        "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi",
        "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul",
        "akreditasi_skor": "370",
        "akreditasi_internasional": [],
        "daya_tampung": 60,
        "dt_snbp": 12,
        "dt_snbt": 18,
        "dt_simak": 30,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 14.500.000)",
        "deskripsi": {
            "id": "Membantu individu berkebutuhan khusus, lansia, atau pasien pascatrauma agar mampu beraktivitas mandiri dalam kehidupan sehari-hari.",
            "en": "Rehabilitates individuals with developmental needs, physical trauma, or elderly conditions to achieve independence in daily occupations."
        },
        "fokus": {
            "id": [
                "Terapi Okupasi Pediatrik (Tumbuh Kembang Anak)",
                "Terapi Okupasi Fisik & Rehabilitasi Pascastroke",
                "Terapi Okupasi Psikososial & Kesehatan Mental",
                "Modifikasi Lingkungan & Alat Bantu Adaptif"
            ],
            "en": [
                "Pediatric Occupational Therapy",
                "Physical Rehabilitation & Stroke Recovery",
                "Psychosocial & Mental Health Therapy",
                "Assistive Adaptive Device Design"
            ]
        },
        "karir": {
            "id": [
                "Okupasi Terapis Klinis Rumah Sakit",
                "Terapis di Pusat Tumbuh Kembang Anak",
                "Konsultan Aksesibilitas Disabilitas & Ergonomi",
                "Penyedia Layanan Rehabilitasi Mandiri"
            ],
            "en": [
                "Clinical Hospital Occupational Therapist",
                "Pediatric Developmental Therapist",
                "Accessibility & Assistive Tech Consultant",
                "Rehabilitation Practice Director"
            ]
        }
    },
    {
        "id": "d3-akuntansi",
        "kode": "15202",
        "nama": "Akuntansi",
        "nama_en": "Accounting (Diploma 3)",
        "jenjang": "D3",
        "kategori": "Diploma 3",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi",
        "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul",
        "akreditasi_skor": "376",
        "akreditasi_internasional": [],
        "daya_tampung": 90,
        "dt_snbp": 18,
        "dt_snbt": 27,
        "dt_simak": 45,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Pendidikan vokasi teknisi akuntansi handal yang menguasai pencatatan jurnal, penyusunan laporan keuangan digital, dan software akuntansi modern (SAP/Accurate).",
            "en": "Vocational accounting technician degree mastering bookkeeping, digital financial statements, and enterprise software (SAP/Accurate)."
        },
        "fokus": {
            "id": [
                "Penyusunan Laporan Keuangan Berbasis Komputer",
                "Pengoperasian Software ERP & SAP Akuntansi",
                "Pemeriksaan Bukti Transaksi & Audit Lapangan",
                "Perhitungan Biaya Pokok Produksi (Costing)"
            ],
            "en": [
                "Computerized Financial Statement Prep",
                "SAP & ERP Accounting Software Operations",
                "Field Audit Transaction Testing",
                "Cost Accounting & Variance Analysis"
            ]
        },
        "karir": {
            "id": [
                "Staff Accounting & Keuangan Korporasi",
                "Junior Auditor KAP",
                "Cost Accounting Specialist Manufaktur",
                "Payroll Accountant"
            ],
            "en": [
                "Corporate Accounting Staff",
                "Junior Auditor at Public Accounting Firm",
                "Manufacturing Cost Accountant",
                "Payroll & General Ledger Specialist"
            ]
        }
    },
    {
        "id": "d3-perbankan-dan-keuangan",
        "kode": "15203",
        "nama": "Perbankan dan Keuangan",
        "nama_en": "Banking and Finance (Diploma 3)",
        "jenjang": "D3",
        "kategori": "Diploma 3",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi",
        "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul",
        "akreditasi_skor": "374",
        "akreditasi_internasional": [],
        "daya_tampung": 85,
        "dt_snbp": 17,
        "dt_snbt": 25,
        "dt_simak": 43,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Membekali praktisi operasional perbankan dengan pemahaman analisis kredit, transaksi valuta asing, kepatuhan perbankan, dan fintech payment gateway.",
            "en": "Prepares banking professionals in credit underwriting, foreign exchange transactions, regulatory compliance, and digital payment fintech."
        },
        "fokus": {
            "id": [
                "Operasional Cabang Bank & Customer Service",
                "Analisis Kelayakan Kredit & Manajemen Risiko Pinjaman",
                "Pasar Modal & Instrumen Investasi Finansial",
                "Teknologi Keuangan (Fintech) & Pembayaran Digital"
            ],
            "en": [
                "Branch Banking Operations",
                "Credit Risk Underwriting & Appraisal",
                "Capital Market & Investment Instruments",
                "Fintech & Digital Payments Systems"
            ]
        },
        "karir": {
            "id": [
                "Customer Service / Operations Officer Bank",
                "Junior Credit Analyst Perbankan",
                "Financial Advisor / Bancassurance Specialist",
                "Fintech Operations Associate"
            ],
            "en": [
                "Banking Operations Officer",
                "Junior Credit Underwriting Analyst",
                "Wealth & Bancassurance Specialist",
                "Fintech Payment Operations Lead"
            ]
        }
    },
    {
        "id": "d3-hubungan-masyarakat",
        "kode": "15204",
        "nama": "Hubungan Masyarakat",
        "nama_en": "Public Relations (Diploma 3)",
        "jenjang": "D3",
        "kategori": "Diploma 3",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi",
        "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul",
        "akreditasi_skor": "375",
        "akreditasi_internasional": [],
        "daya_tampung": 80,
        "dt_snbp": 16,
        "dt_snbt": 24,
        "dt_simak": 40,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Praktik kehumasan taktis mencakup penulisan siaran pers, pengelolaan media sosial korporasi, keprotokolan resmi, dan manajemen krisis reputasi.",
            "en": "Tactical public relations practice including press release drafting, corporate social media management, protocol, and reputation crisis handling."
        },
        "fokus": {
            "id": [
                "Penulisan Naskah Humas & Press Release",
                "Keprotokolan & Master of Ceremony (MC)",
                "Manajemen Media Sosial & Komunitas Brand",
                "Teknik Wawancara Media & Konferensi Pers"
            ],
            "en": [
                "PR Press Release & Feature Writing",
                "Official Protocol & Event Hosting (MC)",
                "Corporate Social Media Management",
                "Media Relations & Press Conferences"
            ]
        },
        "karir": {
            "id": [
                "Public Relations Officer",
                "Corporate Social Media Specialist",
                "Media Relations Coordinator",
                "Event Organizer & Protocol Lead"
            ],
            "en": [
                "Corporate PR Officer",
                "Social Media Community Manager",
                "Media Relations Coordinator",
                "Protocol & Corporate Event Specialist"
            ]
        }
    },
    {
        "id": "d3-penyiaran-multimedia",
        "kode": "15205",
        "nama": "Penyiaran Multimedia",
        "nama_en": "Broadcasting and Multimedia (Diploma 3)",
        "jenjang": "D3",
        "kategori": "Diploma 3",
        "rumpun": "Soshum",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi",
        "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul",
        "akreditasi_skor": "373",
        "akreditasi_internasional": [],
        "daya_tampung": 75,
        "dt_snbp": 15,
        "dt_snbt": 22,
        "dt_simak": 38,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Teknik penyiaran televisi dan radio modern, pengoperasian switcher siaran langsung, tata audio siaran, dan pembuatan program podcast video.",
            "en": "Television and radio broadcast engineering, live switcher operations, broadcast audio design, and podcast programming."
        },
        "fokus": {
            "id": [
                "Operasional Studio Televisi & Switcher Siaran",
                "Teknik Tata Suara & Radio Broadcasting",
                "Produksi Live Streaming Skala Profesional",
                "Penulisan Skenario Program Siaran"
            ],
            "en": [
                "TV Studio Camera & Live Switcher Ops",
                "Broadcast Audio Engineering",
                "Professional Multi-Camera Live Streaming",
                "Broadcast Scriptwriting & Programming"
            ]
        },
        "karir": {
            "id": [
                "Broadcasting Technical Director",
                "Camera Operator / Switcher Operator",
                "Audio Broadcast Engineer",
                "Live Streaming Technical Producer"
            ],
            "en": [
                "Television Technical Director",
                "Broadcast Camera / Switcher Operator",
                "Sound Engineer for Broadcast",
                "Live Streaming Media Producer"
            ]
        }
    },
    {
        "id": "d3-administrasi-rumah-sakit",
        "kode": "15206",
        "nama": "Administrasi Rumah Sakit",
        "nama_en": "Hospital Administration (Diploma 3)",
        "jenjang": "D3",
        "kategori": "Diploma 3",
        "rumpun": "Kesehatan",
        "lokasi": "Kampus UI Depok (Jawa Barat)",
        "fakultas": "Program Pendidikan Vokasi",
        "fakultas_singkatan": "Vokasi",
        "akreditasi": "Unggul",
        "akreditasi_skor": "375",
        "akreditasi_internasional": [],
        "daya_tampung": 85,
        "dt_snbp": 17,
        "dt_snbt": 25,
        "dt_simak": 43,
        "website": "https://vokasi.ui.ac.id",
        "ukt_rentang": "Kelompok 1 (Rp 500.000) - Kelompok 11 (Rp 13.500.000)",
        "deskripsi": {
            "id": "Manajemen rekam medis elektronik, klaim asuransi BPJS Kesehatan, logistik farmasi rumah sakit, dan penerimaan pasien rawat inap/jalan.",
            "en": "Electronic medical records management, BPJS health insurance claims adjudication, hospital pharmacy logistics, and admissions administration."
        },
        "fokus": {
            "id": [
                "Manajemen Rekam Medis & Koding Penyakit (ICD-10)",
                "Verifikasi Klaim Asuransi & BPJS Kesehatan",
                "Manajemen Logistik & Farmasi Rumah Sakit",
                "Pelayanan Admisi & Front-Office Pasien"
            ],
            "en": [
                "Medical Records & Disease Coding (ICD-10)",
                "BPJS & Private Insurance Claims Review",
                "Hospital Pharmacy Supply Chain Operations",
                "Patient Admissions & Front Desk Management"
            ]
        },
        "karir": {
            "id": [
                "Medical Records & Billing Specialist",
                "Hospital Insurance Claims Verifier",
                "Healthcare Front-Office Coordinator",
                "Hospital Supply Chain Administrator"
            ],
            "en": [
                "Hospital Admissions & Billing Officer",
                "Health Insurance Claims Adjudicator",
                "Medical Records Administrator",
                "Hospital Logistics Specialist"
            ]
        }
    }
]

def generate_datasets():
    print(f"Generating UI study program dataset... Total programs: {len(RAW_PRODI)}")
    
    # 1. Write JSON
    json_path = os.path.join(DATA_DIR, "ui_prodi.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(RAW_PRODI, f, indent=2, ensure_ascii=False)
    print(f"Written: {json_path}")

    # 2. Extract faculties metadata
    faculties_map = {}
    for p in RAW_PRODI:
        f_code = p["fakultas_singkatan"]
        if f_code not in faculties_map:
            faculties_map[f_code] = {
                "singkatan": f_code,
                "nama": p["fakultas"],
                "lokasi": p["lokasi"]
            }

    # 3. Write JS (for static web consumption)
    js_path = os.path.join(DATA_DIR, "ui_prodi.js")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("// Dataset Resmi Direktori Program Studi Universitas Indonesia (UI)\n")
        f.write(f"// Diperbarui: {datetime.date.today().strftime('%d %B %Y')}\n\n")
        f.write("window.UI_METADATA = " + json.dumps(UI_METADATA, indent=2, ensure_ascii=False) + ";\n\n")
        f.write("window.UI_FACULTIES = " + json.dumps(faculties_map, indent=2, ensure_ascii=False) + ";\n\n")
        f.write("window.UI_PRODI_DATA = " + json.dumps(RAW_PRODI, indent=2, ensure_ascii=False) + ";\n")
    print(f"Written: {js_path}")

    # 4. Write CSV
    csv_path = os.path.join(DATA_DIR, "ui_prodi.csv")
    csv_fields = [
        "id", "kode", "nama", "nama_en", "jenjang", "kategori", "rumpun",
        "fakultas", "fakultas_singkatan", "lokasi", "akreditasi", "akreditasi_skor",
        "akreditasi_internasional", "daya_tampung", "dt_snbp", "dt_snbt", "dt_simak",
        "website", "ukt_rentang"
    ]
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for p in RAW_PRODI:
            row = {
                "id": p["id"],
                "kode": p["kode"],
                "nama": p["nama"],
                "nama_en": p["nama_en"],
                "jenjang": p["jenjang"],
                "kategori": p["kategori"],
                "rumpun": p["rumpun"],
                "fakultas": p["fakultas"],
                "fakultas_singkatan": p["fakultas_singkatan"],
                "lokasi": p["lokasi"],
                "akreditasi": p["akreditasi"],
                "akreditasi_skor": p["akreditasi_skor"],
                "akreditasi_internasional": "; ".join(p["akreditasi_internasional"]),
                "daya_tampung": p["daya_tampung"],
                "dt_snbp": p["dt_snbp"],
                "dt_snbt": p["dt_snbt"],
                "dt_simak": p["dt_simak"],
                "website": p["website"],
                "ukt_rentang": p["ukt_rentang"]
            }
            writer.writerow({k: _csv_safe(v) for k, v in row.items()})
    print(f"Written: {csv_path}")

    # 5. Write metadata.json
    now = datetime.datetime.now()
    metadata_path = os.path.join(DATA_DIR, "metadata.json")
    meta_content = {
        "title": "Universitas Indonesia Study Programs & Accreditation Directory",
        "university": "Universitas Indonesia",
        "acronym": "UI",
        "last_updated_iso": now.isoformat(),
        "last_updated_date": now.strftime("%d %B %Y"),
        "total_prodi": len(RAW_PRODI),
        "total_fakultas": len(faculties_map),
        "total_s1": sum(1 for p in RAW_PRODI if p["jenjang"] == "S1"),
        "total_vokasi": sum(1 for p in RAW_PRODI if p["jenjang"] in ("D3", "D4")),
        "total_pascasarjana": sum(1 for p in RAW_PRODI if p["jenjang"] in ("S2", "S3")),
        "total_unggul": sum(1 for p in RAW_PRODI if p["akreditasi"] == "Unggul"),
        "total_akreditasi_internasional": sum(1 for p in RAW_PRODI if len(p["akreditasi_internasional"]) > 0),
        "source": "https://penerimaan.ui.ac.id",
        "license": "MIT"
    }
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(meta_content, f, indent=2, ensure_ascii=False)
    print(f"Written: {metadata_path}")
    print("Dataset generation completed successfully.")

if __name__ == "__main__":
    generate_datasets()
