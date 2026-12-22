"""Windows entry lookup keeps exact names, directory precedence and the skill gate."""
import os
from pathlib import Path
import pytest
from vmware_pilot import dispatcher as dispatcher


def plant(directory, name):
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / name
    path.write_bytes(b'fixture; resolution only')
    path.chmod(0o755)
    return path


@pytest.fixture
def windows_lookup(tmp_path, monkeypatch):
    beside, path = tmp_path/'interpreter', tmp_path/'path'
    monkeypatch.setattr(dispatcher.sys, 'platform', 'win32')
    monkeypatch.setattr(dispatcher, '_interpreter_bin', lambda: beside)
    monkeypatch.setenv('PATH', str(path))
    return beside, path


@pytest.mark.parametrize('where', [0, 1])
def test_exact_windows_exe_is_found(windows_lookup, where):
    expected = plant(windows_lookup[where], 'vmware-monitor-mcp.exe')
    assert Path(dispatcher.resolve_command('monitor')) == expected


def test_interpreter_directory_beats_path(windows_lookup):
    expected = plant(windows_lookup[0], 'vmware-monitor-mcp')
    plant(windows_lookup[1], 'vmware-monitor-mcp.exe')
    assert Path(dispatcher.resolve_command('monitor')) == expected


def test_exe_beats_legacy_name_in_same_directory(windows_lookup):
    expected = plant(windows_lookup[0], 'vmware-monitor-mcp.exe')
    plant(windows_lookup[0], 'vmware-monitor-mcp')
    assert Path(dispatcher.resolve_command('monitor')) == expected


@pytest.mark.parametrize('suffix', ['.cmd', '.bat', '.com'])
def test_pathext_shell_variants_do_not_resolve(windows_lookup, suffix):
    plant(windows_lookup[1], 'vmware-monitor-mcp'+suffix)
    with pytest.raises(dispatcher.DispatchRefusedError, match='not installed'):
        dispatcher.resolve_command('monitor')


def test_relative_path_is_skipped_before_absolute_install(windows_lookup, tmp_path, monkeypatch):
    relative = tmp_path/'relative';plant(relative, 'vmware-monitor-mcp.exe')
    expected = plant(windows_lookup[1], 'vmware-monitor-mcp.exe')
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv('PATH', 'relative'+os.pathsep+str(windows_lookup[1]))
    assert Path(dispatcher.resolve_command('monitor')) == expected


@pytest.mark.parametrize('skill', ['pilot', 'unknown', '../monitor'])
def test_planted_exe_cannot_bypass_skill_gate(windows_lookup, skill):
    for name in ['vmware-pilot-mcp.exe', 'vmware-unknown-mcp.exe', 'vmware-monitor-mcp.exe']:
        plant(windows_lookup[0], name)
    with pytest.raises(dispatcher.DispatchRefusedError):
        dispatcher.resolve_command(skill)
