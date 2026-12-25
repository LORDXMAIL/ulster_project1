from app import app


def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_create_and_like_video():
    client = app.test_client()
    create_res = client.post(
        "/api/videos",
        json={"title": "Test Clip", "url": "https://example.com/clip.mp4"},
    )
    assert create_res.status_code == 201
    video_id = create_res.get_json()["id"]

    like_res = client.post(f"/api/videos/{video_id}/like")
    assert like_res.status_code == 200
    assert like_res.get_json()["likes"] == 1