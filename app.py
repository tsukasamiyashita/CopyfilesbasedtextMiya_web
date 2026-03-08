import streamlit as st
import re
import zipfile
import io

# ページの設定
st.set_page_config(page_title="CopyfilesbasedtextMiya Web", layout="centered")

st.title("CopyfilesbasedtextMiya Web版")
st.write("指定したキーワードがファイル名に含まれるファイルを抽出し、ZIP形式でダウンロードできるツールです。")

# 1. 検索キーワード入力エリア
st.header("1. 検索キーワードを入力")
st.write("※1行に1つ入力してください")
keywords_input = st.text_area("検索キーワード", height=150)

# 2. ファイルアップロードエリア (フォルダ指定の代わり)
st.header("2. 検索対象のファイルを追加")
uploaded_files = st.file_uploader(
    "対象となるファイルをすべて選択（またはドラッグ＆ドロップ）してください", 
    accept_multiple_files=True
)

# 3. 実行ボタンと処理
if st.button("検索と抽出を開始", type="primary"):
    keywords = [line.strip() for line in keywords_input.splitlines() if line.strip()]
    
    if not keywords:
        st.warning("検索キーワードを入力してください。")
    elif not uploaded_files:
        st.warning("ファイルをアップロードしてください。")
    else:
        # 正規表現パターンの作成
        pattern = re.compile("|".join(re.escape(k) for k in keywords))
        
        # メモリ上にZIPファイルを作成するためのバッファ
        zip_buffer = io.BytesIO()
        matched_count = 0
        
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
            for uploaded_file in uploaded_files:
                # ファイル名がキーワードにヒットするか判定
                if pattern.search(uploaded_file.name):
                    # ヒットしたファイルをZIPに追加
                    zip_file.writestr(uploaded_file.name, uploaded_file.read())
                    matched_count += 1
        
        # 結果の表示とダウンロードボタンの生成
        if matched_count > 0:
            st.success(f"{matched_count} 件のファイルがヒットしました！")
            st.download_button(
                label="ヒットしたファイルをZIPで一括ダウンロード",
                data=zip_buffer.getvalue(),
                file_name="matched_files.zip",
                mime="application/zip"
            )
        else:
            st.info("キーワードに一致するファイルは見つかりませんでした。")