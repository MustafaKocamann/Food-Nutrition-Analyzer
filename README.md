<div align="center">

# 🥗 Food Nutrition Analyzer

### AI-Powered Nutrition Analysis with Gemini, LlamaIndex and Streamlit

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Inter&weight=700&size=24&duration=2500&pause=700&color=22C55E&center=true&vCenter=true&width=850&lines=Ask+nutrition+questions;Search+local+nutrition+documents;Generate+AI-powered+food+insights;Analyze+macros%2C+vitamins+and+minerals" alt="Typing SVG" />

<br/>
<br/>

<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
<img src="https://img.shields.io/badge/Google%20Gemini-LLM-4285F4?style=for-the-badge&logo=google&logoColor=white" />
<img src="https://img.shields.io/badge/LlamaIndex-RAG-6A5ACD?style=for-the-badge" />
<img src="https://img.shields.io/badge/Semantic%20Search-Enabled-14B8A6?style=for-the-badge" />
<img src="https://img.shields.io/badge/YAML-Config-F97316?style=for-the-badge" />
<img src="https://img.shields.io/badge/Tests-Pytest-0EA5E9?style=for-the-badge" />

<br/>
<br/>

> Kullanıcıdan gelen besin veya beslenme sorularını analiz eden,  
> yerel besin dokümanları üzerinde semantic search yapan,  
> Gemini destekli modern bir AI nutrition assistant projesi.

</div>

---

## 📌 Proje Hakkında

**Food Nutrition Analyzer**, kullanıcıların herhangi bir besin maddesi veya beslenme sorusu hakkında yapay zekâ destekli analiz almasını sağlayan bir AI uygulamasıdır.

Uygulama, kullanıcının sorusunu alır, yerel besin veri dosyaları üzerinden ilgili bağlamı bulur ve Google Gemini modeliyle açıklayıcı, düzenli ve okunabilir bir besin analizi üretir.

Kullanıcı şu tarz sorular sorabilir:

```text
Hangi meyveler potasyum açısından zengindir?

Muz potasyum açısından zengin mi?

Protein açısından zengin yiyecekler nelerdir?

Avokado ile muz besin değerleri açısından nasıl karşılaştırılır?

Lif açısından zengin besinler hangileridir?
```

---

## ✨ Özellikler

<table>
  <tr>
    <td><b>🥗 Besin Analizi</b></td>
    <td>Kullanıcıdan gelen besin adı veya beslenme sorusuna göre açıklayıcı analiz üretir.</td>
  </tr>
  <tr>
    <td><b>🧠 Gemini LLM</b></td>
    <td>Google Gemini modeli kullanılarak doğal dilde besin açıklamaları oluşturulur.</td>
  </tr>
  <tr>
    <td><b>🔍 Semantic Search</b></td>
    <td>LlamaIndex ile yerel nutrition dokümanları üzerinde anlamsal arama yapılır.</td>
  </tr>
  <tr>
    <td><b>📄 Local Knowledge Base</b></td>
    <td><code>data/nutrition_data.txt</code> dosyasındaki özel besin bilgileri kullanılır.</td>
  </tr>
  <tr>
    <td><b>🧩 Modüler Mimari</b></td>
    <td>LLM, RAG, servis, şema, API ve config katmanları ayrılmıştır.</td>
  </tr>
  <tr>
    <td><b>🖥️ Streamlit UI</b></td>
    <td>Kullanıcıların kolayca soru sorabileceği interaktif arayüz sunar.</td>
  </tr>
  <tr>
    <td><b>⚙️ Config Yönetimi</b></td>
    <td><code>.env</code> ve <code>config/config.yaml</code> üzerinden ayar yönetimi yapılır.</td>
  </tr>
  <tr>
    <td><b>📝 Logging</b></td>
    <td>Uygulama akışı ve hata takibi için merkezi logging yapısı kullanılır.</td>
  </tr>
  <tr>
    <td><b>🧪 Test Yapısı</b></td>
    <td><code>tests/</code> klasörü altında API testleri için test yapısı bulunur.</td>
  </tr>
</table>

---

## 🧠 Kullanılan Teknikler

Bu bölümde yalnızca projede kullanılan veya proje hiyerarşisinde aktif olarak yer alan teknikler listelenmiştir.

| Teknik / Araç | Kullanım Amacı |
|---|---|
| **Python** | Ana geliştirme dili |
| **Streamlit** | Kullanıcı arayüzü |
| **Google Gemini API** | LLM tabanlı yanıt üretimi |
| **google-genai** | Gemini API istemcisi |
| **LlamaIndex** | Yerel dokümanlar üzerinde RAG / semantic search |
| **Local TXT Knowledge Base** | Besin bilgilerinin tutulduğu veri kaynağı |
| **YAML Config** | Uygulama, model ve path ayarları |
| **Environment Variables** | API key gibi gizli bilgilerin yönetimi |
| **Logging Layer** | Loglama ve hata takibi |
| **Custom Exceptions** | Hata yönetimini standartlaştırma |
| **Service Layer** | İş mantığını UI ve API katmanından ayırma |
| **Schema Layer** | Nutrition veri modellerini düzenleme |
| **API Layer** | Uygulamanın endpoint/API tarafı için ayrılmış katman |
| **Pytest** | Test yapısı |
| **uv / pyproject.toml** | Bağımlılık ve proje yönetimi |

---

## 🏗️ Mimari Akış

```mermaid
flowchart TD
    A[User Query] --> B[Streamlit UI]
    B --> C[Nutrition Service]
    C --> D[RAG Retriever]
    D --> E[Local Nutrition Data]
    E --> F[Retrieved Context]
    F --> G[Prompt Builder]
    G --> H[Gemini Client]
    H --> I[Generated Nutrition Analysis]
    I --> J[Result UI]

    style A fill:#0f172a,stroke:#22c55e,color:#f8fafc
    style B fill:#111827,stroke:#14b8a6,color:#f8fafc
    style C fill:#111827,stroke:#22c55e,color:#f8fafc
    style D fill:#111827,stroke:#8b5cf6,color:#f8fafc
    style E fill:#1e293b,stroke:#f97316,color:#f8fafc
    style G fill:#111827,stroke:#14b8a6,color:#f8fafc
    style H fill:#111827,stroke:#4285F4,color:#f8fafc
    style J fill:#0f172a,stroke:#22c55e,color:#f8fafc
```

---

## 📁 Proje Hiyerarşisi

```text
Food Nutrition Analyzer/
│
├── config/
│   └── config.yaml
│
├── data/
│   └── nutrition_data.txt
│
├── src/
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   └── app_api.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   └── logging.py
│   │
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── gemini_client.py
│   │   └── prompts.py
│   │
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── index_builder.py
│   │   └── retriever.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── nutrition.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── nutrition_service.py
│   │
│   └── utils/
│       └── __init__.py
│
├── tests/
│   ├── __init__.py
│   └── test_api.py
│
├── .env
├── .gitignore
├── .python-version
├── api.py
├── app.py
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```

---

## 🧩 Katmanların Görevleri

### `src/core`

Uygulamanın temel altyapı katmanıdır.

```text
config.py       → .env ve config.yaml ayarlarını yönetir
exceptions.py   → özel hata sınıflarını içerir
logging.py      → merkezi log yapılandırmasını sağlar
```

---

### `src/llm`

LLM sağlayıcısı ile ilgili kodları içerir.

```text
base.py          → LLM sağlayıcıları için temel arayüz
gemini_client.py → Google Gemini istemcisi
prompts.py       → Nutrition analysis prompt şablonları
```

Bu katman sayesinde Gemini çağrıları servis katmanından ayrılır.

---

### `src/rag`

Semantic search ve local document retrieval tarafını içerir.

```text
index_builder.py → Yerel nutrition dokümanlarından index oluşturma
retriever.py     → Kullanıcı sorusuna göre ilgili context'i getirme
```

Bu katman, `data/nutrition_data.txt` dosyasındaki özel bilgileri kullanarak LlamaIndex tabanlı retrieval yapılmasını sağlar.

---

### `src/services`

İş mantığının bulunduğu katmandır.

```text
nutrition_service.py → Nutrition analiz akışını yönetir
```

Genel akış:

```text
Kullanıcı sorusu
→ RAG context retrieval
→ Prompt oluşturma
→ Gemini response
→ UI/API katmanına sonuç döndürme
```

---

### `src/schemas`

Nutrition ile ilgili veri modellerinin bulunduğu katmandır.

```text
nutrition.py → Nutrition request / response şemaları
```

---

### `src/api`

API tarafı için ayrılmış katmandır.

```text
app_api.py → Nutrition analiz endpoint/API uygulama yapısı
```

---

### `app.py`

Streamlit arayüzünün giriş noktasıdır.

```text
streamlit run app.py
```

---

### `main.py`

Terminal veya lokal test çalıştırmaları için ana giriş dosyasıdır.

---

## 🔍 Nasıl Çalışır?

<details>
<summary><b>1. Kullanıcı soru girer</b></summary>

Kullanıcı Streamlit arayüzünden bir besin adı veya beslenme sorusu girer.

Örnek:

```text
Hangi meyveler potasyum açısından zengindir?
```

</details>

<details>
<summary><b>2. Nutrition Service devreye girer</b></summary>

Kullanıcının girdiği soru `NutritionService` katmanına gönderilir.

Servis katmanı; UI, LLM ve RAG parçalarını birbirinden ayırarak temiz bir iş akışı sağlar.

</details>

<details>
<summary><b>3. RAG katmanı local veride arama yapar</b></summary>

LlamaIndex tabanlı retrieval yapısı, `data/nutrition_data.txt` içindeki ilgili bilgileri bulur.

Bu sayede model yalnızca genel bilgisine değil, projedeki özel nutrition verilerine de dayanır.

</details>

<details>
<summary><b>4. Prompt hazırlanır</b></summary>

Kullanıcı sorusu ve retrieved context birleştirilerek Gemini için nutrition odaklı prompt oluşturulur.

</details>

<details>
<summary><b>5. Gemini cevap üretir</b></summary>

Gemini, gelen prompt üzerinden besin analizi üretir.

Yanıt genellikle şu bölümleri içerir:

```text
Kısa Özet
Temel Besin Değerleri
Vitamin ve Mineral İçeriği
Sağlık Açısından Değerlendirme
Dikkat Edilmesi Gerekenler
Akıllı Gıda Eşleştirmeleri
Sağlık Puanı
```

</details>

<details>
<summary><b>6. Sonuç kullanıcıya gösterilir</b></summary>

Üretilen analiz Streamlit arayüzünde okunabilir bir rapor olarak gösterilir.

</details>

---

## 🧪 Örnek Kullanım Senaryoları

### Potasyum odaklı soru

```text
Hangi meyveler potasyum açısından zengindir?
```

### Tek besin analizi

```text
Muzun temel besin değerleri nelerdir?
```

### Karşılaştırmalı analiz

```text
Avokado ile muz besin değerleri açısından nasıl karşılaştırılır?
```

### Makro odaklı soru

```text
Protein açısından zengin yiyecekler nelerdir?
```

### Lif odaklı soru

```text
Lif açısından zengin besinler hangileridir?
```

---

## ⚙️ Kurulum

### 1. Repository'yi klonla

```bash
git clone <repository-url>
cd "Food Nutrition Analyzer"
```

---

### 2. Bağımlılıkları yükle

Projede `pyproject.toml` ve `uv.lock` bulunduğu için `uv` ile kurulum yapılabilir:

```bash
uv sync
```

Alternatif olarak pip kullanıyorsan:

```bash
pip install -U streamlit google-genai python-dotenv pyyaml loguru llama-index pytest
```

---

## 🔐 Ortam Değişkenleri

Proje kök dizininde `.env` dosyası oluştur:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

> `.env` dosyasını GitHub'a göndermeyin. API key gibi gizli bilgiler bu dosyada tutulmalıdır.

---

## ⚙️ Config Dosyası

`config/config.yaml` dosyası uygulama ayarlarını merkezi olarak yönetmek için kullanılır.

Örnek yapı:

```yaml
app:
  name: "Food Nutrition Analyzer"
  version: "0.1.0"

llm:
  provider: "gemini"
  model: "gemini-3.5-flash"
  temperature: 0.3
  max_output_tokens: 1400

paths:
  data_dir: "data"
  nutrition_data: "data/nutrition_data.txt"

logging:
  level: "INFO"

rag:
  enabled: true
  top_k: 5
```

---

## 🚀 Çalıştırma

### Streamlit arayüzünü başlat

```bash
streamlit run app.py
```

---

### Terminal üzerinden çalıştır

```bash
python main.py
```

---

### API giriş dosyasını çalıştırmak için

Projedeki API yapısı `api.py` ve `src/api/app_api.py` dosyaları üzerinden ayrılmıştır.

Kendi yapılandırmana göre API tarafını şu dosyalar üzerinden çalıştırabilirsin:

```bash
python api.py
```

---

## 🧪 Testleri Çalıştırma

Projede `tests/` klasörü altında test yapısı bulunmaktadır.

```bash
pytest
```

Belirli test dosyasını çalıştırmak için:

```bash
pytest tests/test_api.py
```

---

## 📄 Local Nutrition Data

Uygulamanın local knowledge base dosyası:

```text
data/nutrition_data.txt
```

Bu dosya, semantic search için kullanılan temel besin bilgilerini içerir.

Örnek içerik yapısı:

```text
Bananas are an excellent source of potassium, vitamin B6, and vitamin C.

Avocados are rich in healthy monounsaturated fats, potassium, folate, magnesium, and vitamin E.

Spinach is packed with iron, calcium, magnesium, vitamin A, vitamin C, vitamin K, and folate.
```

Bu dosya genişletildikçe uygulamanın domain bilgisi ve RAG cevap kalitesi güçlenir.

---

## 🧠 Prompt Yapısı

Prompt katmanı `src/llm/prompts.py` altında tutulur.

Amaç:

- Kullanıcı sorusunu anlamak
- Retrieved nutrition context'i kullanmak
- Gemini modeline temiz ve kontrollü görev vermek
- Medikal teşhis veya tedavi iddiasından kaçınmak
- Cevabı eğitim amaçlı ve okunabilir üretmek

Beklenen yanıt yapısı:

```text
## Besin Analizi

### Kısa Özet

### Temel Besin Değerleri

### Vitamin ve Mineral İçeriği

### Sağlık Açısından Değerlendirme

### Dikkat Edilmesi Gerekenler

### Akıllı Gıda Eşleştirmeleri

### Sağlık Puanı
```

---

## 📝 Logging ve Hata Yönetimi

Proje içinde logging ve custom exception yapısı ayrılmıştır.

```text
src/core/logging.py
src/core/exceptions.py
```

Bu yapı sayesinde:

- Config hataları ayrıştırılabilir.
- LLM provider hataları yönetilebilir.
- RAG / retrieval hataları takip edilebilir.
- Nutrition analysis sırasında oluşan problemler daha okunabilir hale gelir.
- UI ve servis katmanı gereksiz traceback ile kirlenmez.

---

## 🧬 Uygulama Akışı

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Streamlit UI
    participant S as Nutrition Service
    participant R as RAG Retriever
    participant D as nutrition_data.txt
    participant P as Prompt Builder
    participant G as Gemini Client

    U->>UI: Besin sorusu girer
    UI->>S: analyze(query)
    S->>R: retrieve_context(query)
    R->>D: local nutrition data search
    D-->>R: related nutrition context
    R-->>S: retrieved context
    S->>P: build prompt
    P-->>S: final prompt
    S->>G: generate(prompt)
    G-->>S: AI nutrition analysis
    S-->>UI: markdown response
    UI-->>U: nutrition report
```

---

## 📊 Streamlit UI

Streamlit arayüzü üzerinden kullanıcı:

- Besin adı girebilir.
- Beslenme sorusu sorabilir.
- Gemini tarafından oluşturulan analizi görüntüleyebilir.
- Local nutrition data destekli yanıtlar alabilir.

Çalıştırma:

```bash
streamlit run app.py
```

---

## ✅ Mevcut Durum

- [x] Modüler proje yapısı
- [x] Streamlit arayüzü
- [x] Gemini LLM entegrasyonu
- [x] LlamaIndex RAG katmanı
- [x] Local nutrition data kullanımı
- [x] Config dosyası
- [x] Environment variable yönetimi
- [x] Logging yapısı
- [x] Custom exception yapısı
- [x] Service layer
- [x] Schema layer
- [x] API layer
- [x] Test klasörü

---

## 🧭 Geliştirme Notları

Bu README yalnızca projede mevcut olan teknikleri ve proje hiyerarşisinde görünen yapıları açıklar.

Şu teknikler bu README'ye özellikle eklenmemiştir çünkü mevcut proje yapısında aktif kullanıldığı doğrulanmamıştır:

```text
Docker
Redis
Langfuse
Groq
OpenAI
PostgreSQL
Vector database servisleri
Authentication
CI/CD
Deployment platformları
```

Bu teknolojiler projeye gerçekten eklendiğinde README genişletilebilir.

---

## ⚠️ Sorumluluk Reddi

Bu proje eğitim ve portföy geliştirme amacıyla hazırlanmıştır.

Üretilen yanıtlar genel beslenme bilgisi sağlar. Tıbbi teşhis, tedavi veya kişiye özel sağlık tavsiyesi yerine geçmez.

Özel sağlık durumu, kronik hastalık, alerji, diyet kısıtı veya ilaç kullanımı gibi durumlarda doktor, diyetisyen veya uzman sağlık profesyoneline danışılmalıdır.

---

## 👨‍💻 Geliştirici

<div align="center">

### Mustafa Kocaman

AI, Data Science ve LLM tabanlı uygulamalar geliştirmeye odaklanan bir geliştirici.

<br/>

<img src="https://img.shields.io/badge/Focus-AI%20Engineering-22C55E?style=for-the-badge" />
<img src="https://img.shields.io/badge/Focus-Data%20Science-14B8A6?style=for-the-badge" />
<img src="https://img.shields.io/badge/Focus-LLM%20Apps-8B5CF6?style=for-the-badge" />

</div>

---

<div align="center">

## 🥗 Food Nutrition Analyzer

### AI + Nutrition + Semantic Search

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:22C55E,50:14B8A6,100:4285F4&height=120&section=footer" />

</div>
