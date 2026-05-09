import os
import requests
import time

songs = [
    {
        "title": "Untitled",
        "id": "93b3e199-f950-499b-af53-ed4f0415196b",
        "imageUrl": "https://cdn1.suno.ai/07a58af5.webp",
    },
    {
        "title": "System Failure",
        "id": "61125268-4c26-4b42-afe8-07d0ca9f428c",
        "imageUrl": "https://cdn2.suno.ai/image_large_61125268-4c26-4b42-afe8-07d0ca9f428c.jpeg",
    },
    {
        "title": "System Failure",
        "id": "8ee8b00c-40dc-49d5-9955-d26625bdbc32",
        "imageUrl": "https://cdn2.suno.ai/image_large_8ee8b00c-40dc-49d5-9955-d26625bdbc32.jpeg",
    },
    {
        "title": "American Pharoah",
        "id": "60a69002-8c06-4a85-8af6-aba2c53806f8",
        "imageUrl": "https://cdn2.suno.ai/image_large_60a69002-8c06-4a85-8af6-aba2c53806f8.jpeg",
    },
    {
        "title": "American Pharoah",
        "id": "2928966f-a841-4bff-b32e-0184821f4cbf",
        "imageUrl": "https://cdn2.suno.ai/image_large_2928966f-a841-4bff-b32e-0184821f4cbf.jpeg",
    },
    {
        "title": "Societal Collapse",
        "id": "a50ac983-8021-49d7-8d01-55a2f25bc290",
        "imageUrl": "https://cdn2.suno.ai/image_large_a50ac983-8021-49d7-8d01-55a2f25bc290.jpeg",
    },
    {
        "title": "Societal Collapse",
        "id": "39b939e0-b76e-45c0-bc32-4cc6b6a9009c",
        "imageUrl": "https://cdn2.suno.ai/image_large_39b939e0-b76e-45c0-bc32-4cc6b6a9009c.jpeg",
    },
    {
        "title": "Sparks Fly",
        "id": "3efd86b6-bdb3-47a0-8170-ef11b1321746",
        "imageUrl": "https://cdn2.suno.ai/image_large_3efd86b6-bdb3-47a0-8170-ef11b1321746.jpeg",
    },
    {
        "title": "Sparks Fly",
        "id": "10a5348e-627d-4c6b-adf7-99b2fd59259c",
        "imageUrl": "https://cdn2.suno.ai/image_large_10a5348e-627d-4c6b-adf7-99b2fd59259c.jpeg",
    },
    {
        "title": "The Ritual Continues",
        "id": "cd4244f0-d684-42cc-a819-ba7183b78120",
        "imageUrl": "https://cdn2.suno.ai/image_large_cd4244f0-d684-42cc-a819-ba7183b78120.jpeg",
    },
    {
        "title": "The Ritual Continues",
        "id": "4c0fd62c-4b79-47aa-a713-a74af82344d7",
        "imageUrl": "https://cdn2.suno.ai/image_large_4c0fd62c-4b79-47aa-a713-a74af82344d7.jpeg",
    },
    {
        "title": "Destruction's Right Hand",
        "id": "a218e05f-f2f0-46d8-b33f-fcb1af31942a",
        "imageUrl": "https://cdn2.suno.ai/image_large_a218e05f-f2f0-46d8-b33f-fcb1af31942a.jpeg",
    },
    {
        "title": "Destruction's Right Hand",
        "id": "356b219d-4d6a-4bbd-950d-ee1553269c06",
        "imageUrl": "https://cdn2.suno.ai/image_large_356b219d-4d6a-4bbd-950d-ee1553269c06.jpeg",
    },
    {
        "title": "Ancestral Drum",
        "id": "61f57b21-599c-4a30-b76a-b4f96e15e3e7",
        "imageUrl": "https://cdn2.suno.ai/image_large_61f57b21-599c-4a30-b76a-b4f96e15e3e7.jpeg",
    },
    {
        "title": "Ancestral Drum",
        "id": "8c7c340f-2b52-442e-b437-09fa67976ae9",
        "imageUrl": "https://cdn2.suno.ai/image_large_8c7c340f-2b52-442e-b437-09fa67976ae9.jpeg",
    },
    {
        "title": "We Are All Alive",
        "id": "f7f3882e-6bf5-44ca-b9b1-fe29273b9946",
        "imageUrl": "https://cdn2.suno.ai/image_large_f7f3882e-6bf5-44ca-b9b1-fe29273b9946.jpeg",
    },
    {
        "title": "We Are All Alive",
        "id": "da0902fc-6eb5-47ca-822a-9261d8a94bea",
        "imageUrl": "https://cdn2.suno.ai/image_large_da0902fc-6eb5-47ca-822a-9261d8a94bea.jpeg",
    },
]
FOLDER = "Suno_Covers"


def main():
    if not os.path.exists(FOLDER):
        os.makedirs(FOLDER)
    print(f"🚀 Downloading {len(songs)} covers...")
    for song in songs:
        url = song.get("imageUrl")
        if not url:
            continue
        name = (
            song.get("title", "Untitled")
            .replace("/", "_")
            .replace("\\", "_")
            .replace(":", "-")
        )
        path = f"{FOLDER}/{name} - {song.get('id', '')[:5]}.jpeg"
        if not os.path.exists(path):
            try:
                r = requests.get(url, timeout=10)
                if r.status_code == 200:
                    with open(path, "wb") as f:
                        f.write(r.content)
                    print(f"✅ {name}")
                time.sleep(0.1)
            except:
                print(f"❌ Error: {name}")
    print("\n🎉 All Done!")
    input("Press Enter to exit...")


if __name__ == "__main__":
    main()
