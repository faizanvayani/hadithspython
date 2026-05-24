
import streamlit as st
import requests

st.title("Hadith sahih-bukhari")
response= requests.get("https://hadithapi.com/api/books?apiKey=$2y$10$yxDShKsw9b46af2GSNn1KewIGbj0yelD9O7TSUxaQkOyM1nZ3Scm")
books=response.json()["books"]
bookslist=[f"{b["bookName"]} | {b["bookSlug"]}" for b in books]
bookName=st.selectbox("Select a book", bookslist)
bookslug=bookName.split("|")[1].strip()

responseChapter = requests.get(f"https://hadithapi.com/api/{bookslug}/chapters?apiKey=$2y$10$yxDShKsw9b46af2GSNn1KewIGbj0yelD9O7TSUxaQkOyM1nZ3Scm")

booksChapter=responseChapter.json()["chapters"]
booksChapterlist=[f"{c["chapterNumber"]}|{c["chapterEnglish"]} | {c["chapterUrdu"]} | {c["chapterArabic"]}"  for c in booksChapter]
bookChapterName=st.selectbox("Select a book", booksChapterlist)
chapterNumber=int(bookChapterName.split("|")[0].strip())

hadiths_response=requests.get(f"https://hadithapi.com/public/api/hadiths?apiKey=$2y$10$yxDShKsw9b46af2GSNn1KewIGbj0yelD9O7TSUxaQkOyM1nZ3Scm&book={bookslug}&chapter={chapterNumber}&paginate=100000")

hadiths= hadiths_response.json()["hadiths"]["data"]

for h in hadiths:
    st.subheader(f"Hadith Number: {h['hadithNumber']}")
    st.info(f"Arabic: {h['hadithArabic']}")
    st.success(f"English: {h['hadithEnglish']}")
    st.warning(f"Urdu: {h['hadithUrdu']}")
    
    

