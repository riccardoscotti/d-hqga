def test_package_imports():
    import dhqga.core  # noqa: F401
    import dhqga.problems  # noqa: F401
    from dhqga.distributed.gene_grouping import GeneGroupingStrategy
    from dhqga.distributed.hierarchical import HierarchicalStrategy
    from dhqga.distributed.island import IslandStrategy

    names = {s.name for s in (IslandStrategy, HierarchicalStrategy, GeneGroupingStrategy)}
    assert names == {"island", "hierarchical", "gene_grouping"}
