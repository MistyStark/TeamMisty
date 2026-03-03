# Infinityai — WordPress × SWELL サイト構築キット

Google AI Studio の設計図をもとに、SWELL テーマ用に最適化したファイル一式。

## 📁 フォルダ構成

```
Infinityai/
├── README.md          ← これ
├── css/
│   └── infinityai-custom.css   ← 追加CSSにコピペ
└── html/
    ├── 01_hero-section.html     ← ヒーローセクション
    └── 02_tool-cards.html       ← ツールカード一覧
```

## 🚀 使い方（3ステップ）

### Step 1: CSSを追加
1. WordPress管理画面 → **外観** → **カスタマイズ** → **追加CSS**
2. `css/infinityai-custom.css` の中身を**まるごとコピペ**
3. 「公開」ボタンで保存

### Step 2: ヒーローセクション
1. **固定ページ** → 新規追加（タイトル: ホーム）
2. エディタ右上 **⋮** → **コードエディター** に切り替え
3. `html/01_hero-section.html` の中身をコピペ
4. **ビジュアルエディター** に戻す

### Step 3: ツールカード一覧
1. ヒーローの下にカーソルを置く
2. 再度 **コードエディター** に切り替え
3. `html/02_tool-cards.html` の中身を末尾に追加
4. **ビジュアルエディター** に戻して「公開」

### 仕上げ: フロントページ設定
- **設定** → **表示設定** → 「固定ページ」選択 → ホームページを「ホーム」に設定

## 🎨 カラーパレット

| 名前 | HEX | 用途 |
|------|-----|------|
| Rich Black | `#02040a` | 背景色 |
| Cyber Blue | `#3b82f6` | アクセント・リンク |
| Neon Silver | `#e2e8f0` | 見出し |
| Slate | `#94a3b8` | サブテキスト |
| Body Text | `#cbd5e1` | 本文 |
