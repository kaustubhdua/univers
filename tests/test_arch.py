# SPDX-License-Identifier: Apache-2.0

from univers.arch import split_optdepends


def test_split_optdepends_preserves_version_epoch():
    assert split_optdepends(["tool>=2:1.4-1"]) == {"tool>=2:1.4-1": set()}


def test_split_optdepends_groups_descriptions_by_full_requirement():
    dependencies = [
        "tool>=2:1.4: enable export",
        "tool>=2:1.4: import: optional",
        "tool>=2:1.5: another feature",
        "helper: for display",
        "standalone",
    ]
    assert split_optdepends(dependencies) == {
        "tool>=2:1.4": {"enable export", "import: optional"},
        "tool>=2:1.5": {"another feature"},
        "helper": {"for display"},
        "standalone": set(),
    }


def test_split_optdepends_keeps_non_epoch_descriptions():
    assert split_optdepends(["tool>=2: reason", "helper:compact"]) == {
        "tool>=2": {"reason"},
        "helper": {"compact"},
    }
