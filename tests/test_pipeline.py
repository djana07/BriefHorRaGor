from pipeline.orchestrator import run_pipeline
def test_quality():
    data = run_pipeline()

    # pas vide
    assert len(data) > 0

    # check champs importants
    sample = data[0]

    assert "title" in sample
    assert "release_date" in sample

    print("✅ DATA QUALITY OK")
    
def test_pipeline():
    result = run_pipeline()

    assert isinstance(result, list)
    assert len(result) > 0

    print("✅ PIPELINE OK")

if __name__ == "__main__":
    test_pipeline()