# 📄 Invoice Generator (Google Forms × GAS)

Googleフォームからの報酬申請をもとに  
**請求書（Google Docs / PDF）を自動生成する業務効率化ツール**です。

フォーム送信をトリガーにApps Scriptが起動し、  
請求書作成・PDF生成・履歴記録までを自動化します。

---

## 🚀 システムフロー

Googleフォーム  
↓  
スプレッドシート  
↓  
Apps Script  
↓  
Google Docs 請求書生成  
↓  
PDF生成  
↓  
Drive保存 + IssueLog記録

---

## ✨ 主な機能

- フォーム送信をトリガーに請求書を自動生成
- Google Docsテンプレートから請求書作成
- PDFを自動生成してDriveに保存
- IssueLogシートに発行履歴を記録
- `INV-YYYYMM-XXXX` 形式の請求書IDを自動生成

---

## 🛠 技術スタック

- Google Forms  
- Google Sheets  
- Google Apps Script  
- Google Docs  
- Google Drive  

---

## 📌 想定ユースケース

- 業務委託メンバーの報酬申請
- フリーランスの請求書発行
- 社内業務の請求書管理自動化


---

# ③ README完成イメージ
READMEはこんな構成になります。

           ┌─────────────────────┐
           │   Google Forms      │
           │   報酬申請フォーム   │
           └─────────┬───────────┘
                     │ 送信
                     ▼
           ┌─────────────────────┐
           │   Google Sheets     │
           │   FormResponses     │
           └─────────┬───────────┘
                     │ Trigger
                     ▼
           ┌─────────────────────┐
           │   Apps Script       │
           │   onFormSubmit()    │
           │   請求書生成処理     │
           └─────────┬───────────┘
                     │
          ┌──────────┴───────────┐
          ▼                      ▼
┌─────────────────┐   ┌─────────────────┐
│  Google Docs    │   │  Google Drive   │
│ 請求書テンプレ   │   │ PDF保存フォルダ │
└────────┬────────┘   └────────┬────────┘
         │                     │
         ▼                     ▼
      請求書生成           PDF保存

                ▼
        ┌─────────────────┐
        │   IssueLog      │
        │   発行履歴管理   │
        └─────────────────┘