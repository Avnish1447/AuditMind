from ml.ranking.ranking_engine import RankingEngine


def test_ranking_engine_sorts_descending() -> None:
    ranked = RankingEngine().rank(
        [{"product": "a", "score": 0.2}, {"product": "b", "score": 0.8}]
    )
    assert [item["product"] for item in ranked] == ["b", "a"]
