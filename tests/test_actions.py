"""The button and comment labels the scraper clicks or looks for (Facebook's ARIA names)."""

from scraper.actions import COMMENT_ARTICLE, MORE_COMMENTS, MORE_REPLIES, VIDEO_COMMENTS_BUTTON


def test_more_comments_buttons():
    for label in ("View more comments", "View 12 more comments", "See previous comments", "View hidden comments"):
        assert MORE_COMMENTS.match(label), label
    for label in ("Comment", "Reply", "View 2 replies", "Hide comments"):
        assert not MORE_COMMENTS.match(label), label


def test_reply_expanders():
    for label in ("View 2 replies", "View all 12 replies", "View previous replies", "3 replies", "View 1 reply"):
        assert MORE_REPLIES.search(label), label
    assert not MORE_REPLIES.search("Reply")


def test_video_comment_counter():
    for label in ("Comment, 147 comments", "Comment, 1 comment", "Comment, 1.2K comments"):
        assert VIDEO_COMMENTS_BUTTON.match(label), label
    assert not VIDEO_COMMENTS_BUTTON.match("Leave a comment")


def test_comment_articles_mark_an_open_comment_panel():
    """Videos with few comments have no sort menu; their comments show the panel is open."""
    for label in ("Comment by Vergie Manalo a week ago", "Reply by Briggz Vanie to Vergie Manalo's comment 6 days ago"):
        assert COMMENT_ARTICLE.match(label), label
    assert not COMMENT_ARTICLE.match("Comment, 20 comments")
