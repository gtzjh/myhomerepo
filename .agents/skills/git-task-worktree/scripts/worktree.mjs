import { spawnSync } from 'node:child_process';
import { lstatSync, mkdirSync, realpathSync, rmdirSync } from 'node:fs';
import { dirname, isAbsolute, relative, resolve, sep } from 'node:path';

function git(cwd, ...args) {
  const result = spawnSync('git', ['--no-optional-locks', '-C', cwd, ...args], {
    encoding: 'utf8', maxBuffer: 64 * 1024 * 1024, windowsHide: true,
    env: { ...process.env, GIT_TERMINAL_PROMPT: '0' },
  });
  if (result.error) throw result.error;
  // A URL-only remote can legitimately have no fetch refspec.
  if (args[0] === 'config' && args[1] === '--get-all' && result.status === 1 && !result.stderr) return '';
  if (result.status !== 0) {
    throw new Error(`git ${args[0]} (exit ${result.status}): ${result.stderr.trim() || args.join(' ')}`);
  }
  return result.stdout.replace(/\r?\n$/, '');
}

function registrations(repo) {
  const raw = git(repo, 'worktree', 'list', '--porcelain', '-z');
  return raw.split('\0\0').filter(Boolean).map(record => {
    const fields = record.split('\0').map(field => {
      const space = field.indexOf(' ');
      return space < 0 ? [field, true] : [field.slice(0, space), field.slice(space + 1)];
    });
    return Object.fromEntries(fields);
  });
}

function entry(path) {
  return lstatSync(path, { bigint: true, throwIfNoEntry: false });
}

function inside(root, path) {
  const part = relative(root, path);
  return part === '' || (!isAbsolute(part) && part !== '..' && !part.startsWith('..' + sep));
}

function cleanStatus(path) {
  return git(path, 'status', '--porcelain=v1', '-z', '--untracked-files=all', '--ignore-submodules=none');
}

function branchRef(path) {
  return git(path, 'symbolic-ref', '--quiet', 'HEAD');
}

function verify(primary, target, branch, base, creating) {
  const record = registrations(primary).find(item => relative(item.worktree, target) === '');
  if (!record || record.prunable || record.branch !== 'refs/heads/' + branch ||
      relative(primary, target) === '') throw new Error('Path and task branch do not match a linked worktree');
  const actual = realpathSync(git(target, 'rev-parse', '--show-toplevel'));
  if (relative(actual, target) !== '' || branchRef(target) !== record.branch ||
      relative(realpathSync(git(primary, 'rev-parse', '--path-format=absolute', '--git-common-dir')),
               realpathSync(git(target, 'rev-parse', '--path-format=absolute', '--git-common-dir'))) !== '') {
    throw new Error('Checkout identity differs from repository registration');
  }
  const head = git(target, 'rev-parse', '--verify', 'HEAD^{commit}');
  const clean = cleanStatus(target) === '';
  if (creating && (head !== base || !clean)) throw new Error('Fresh checkout differs from the pinned base or is dirty');
  if (!creating) {
    if (!/^(?:[0-9a-f]{40}|[0-9a-f]{64})$/.test(base) ||
        git(target, 'rev-parse', '--verify', base + '^{commit}') !== base) {
      throw new Error('Expected the full creation commit from the task record');
    }
    git(target, 'merge-base', '--is-ancestor', base, head);
  }
  return { status: creating ? 'created' : 'reused', worktree_path: actual, branch, base_commit: base, head, clean };
}

function conflicts(primary, branch, target, trees) {
  const lines = value => value.split(/\r?\n/).filter(Boolean);
  const remotes = lines(git(primary, 'remote')).sort((a, b) => b.length - a.length);
  const check = (name, source) => {
    // Also catch file/directory ref conflicts such as topic and topic/next.
    if (name === branch || name.startsWith(branch + '/') || branch.startsWith(name + '/')) {
      throw new Error(`Branch conflict: ${source}`);
    }
  };
  for (const ref of lines(git(primary, 'for-each-ref', '--format=%(refname)', 'refs/heads', 'refs/remotes'))) {
    if (ref.startsWith('refs/heads/')) check(ref.slice('refs/heads/'.length), ref);
    else {
      const tail = ref.slice('refs/remotes/'.length);
      const remote = remotes.find(name => tail.startsWith(name + '/')) ?? tail.split('/')[0];
      check(tail.slice(remote.length + 1), ref);
    }
  }
  for (const remote of remotes) {
    // Fetch refspecs may store tracking refs outside refs/remotes/<remote>/.
    const specs = lines(git(primary, 'config', '--get-all', 'remote.' + remote + '.fetch'));
    for (const spec of specs) {
      const [source, destination] = spec.replace(/^\+/, '').split(':');
      if (!source.startsWith('refs/heads/') || !destination?.startsWith('refs/')) continue;
      const [before, after] = source.split('*');
      const fullRef = 'refs/heads/' + branch;
      let mapped;
      if (after === undefined && fullRef === before) mapped = destination;
      if (after !== undefined && fullRef.startsWith(before) && fullRef.endsWith(after) &&
          fullRef.length >= before.length + after.length) {
        mapped = destination.replace('*', () => fullRef.slice(before.length, fullRef.length - after.length));
      }
      if (mapped && lines(git(primary, 'for-each-ref', '--format=%(refname)', mapped)).includes(mapped)) {
        throw new Error('Remote-tracking branch conflict: ' + mapped);
      }
    }
    for (const row of lines(git(primary, 'ls-remote', '--heads', '--', remote))) {
      const ref = row.split('\t')[1];
      if (!ref?.startsWith('refs/heads/')) throw new Error(`Unreadable head from ${remote}`);
      check(ref.slice('refs/heads/'.length), remote + '/' + ref);
    }
  }
  for (const tree of trees) {
    if (tree.branch === 'refs/heads/' + branch || inside(target, tree.worktree) ||
        (relative(tree.worktree, primary) !== '' && inside(tree.worktree, target))) {
      throw new Error('Conflicting worktree registration: ' + tree.worktree);
    }
  }
  if (entry(target)) throw new Error('Target already exists: ' + target);
}

function create(primary, branch, target, baseBranch, trees) {
  if (git(primary, 'check-ref-format', '--branch', branch) !== branch) throw new Error('Expected literal branch name');
  const baseRef = 'refs/heads/' + baseBranch;
  if (branchRef(primary) !== baseRef || cleanStatus(primary)) throw new Error('Primary worktree must be on the clean local base branch');
  const base = git(primary, 'rev-parse', '--verify', baseRef + '^{commit}');
  const common = realpathSync(git(primary, 'rev-parse', '--path-format=absolute', '--git-common-dir'));
  let ancestor = dirname(target);
  const parents = [];
  while (!entry(ancestor)) {
    parents.push(ancestor);
    ancestor = dirname(ancestor);
  }
  if (relative(realpathSync(ancestor), ancestor) !== '' || inside(common, target) ||
      inside(resolve(primary, '.git'), target)) throw new Error('Unsafe worktree destination: ' + target);
  conflicts(primary, branch, target, trees);
  if (inside(primary, target)) git(primary, 'check-ignore', '-q', '--', relative(primary, target) + '/');
  if (branchRef(primary) !== baseRef || git(primary, 'rev-parse', 'HEAD') !== base || cleanStatus(primary)) {
    throw new Error('Primary worktree changed during preflight');
  }
  const owned = [];
  try {
    for (const path of [...parents.reverse(), target]) {
      mkdirSync(path); // Exclusive, including an empty or dangling pre-existing target.
      owned.push({ path, stat: entry(path) });
    }
    git(primary, 'worktree', 'add', '-b', branch, '--', target, base);
    return verify(primary, target, branch, base, true);
  } catch (error) {
    // Git handles checkout rollback. Outside Git, release only our own empty directories.
    // Preserve a registered checkout even if its directory appears empty.
    const residual = { paths: [], branches: [] };
    try {
      const current = registrations(primary);
      for (const { path, stat } of owned.reverse()) {
        const now = entry(path);
        if (!now) continue;
        if (stat?.ino && now.dev === stat.dev && now.ino === stat.ino &&
            !current.some(tree => inside(path, tree.worktree))) {
          try { rmdirSync(path); } catch { /* nonempty, busy or replaced */ }
        }
        if (entry(path)) residual.paths.push(path);
      }
      if ((entry(target) || current.some(tree => relative(tree.worktree, target) === '')) &&
          !residual.paths.includes(target)) residual.paths.push(target);
      const refs = git(primary, 'for-each-ref', '--format=%(refname)', 'refs/heads/' + branch);
      if (refs.split(/\r?\n/).includes('refs/heads/' + branch)) residual.branches.push(branch);
    } catch (inspection) {
      residual.unverified = { path: target, branch, reason: inspection.message };
    }
    throw Object.assign(error, { residual });
  }
}

try {
  const [mode, repo, branch, path, base, ...extra] = process.argv.slice(2);
  if (!['create', 'reuse'].includes(mode) || !repo || !branch || !path || !base || extra.length) {
    throw new Error('Usage: worktree.mjs create|reuse REPO BRANCH PATH BASE_BRANCH|FULL_CREATION_COMMIT');
  }
  const trees = registrations(git(repo, 'rev-parse', '--show-toplevel'));
  if (!trees[0]?.worktree || trees[0].bare) throw new Error('Expected a non-bare primary worktree');
  const primary = realpathSync(trees[0].worktree);
  const target = resolve(primary, path);
  const result = mode === 'create' ? create(primary, branch, target, base, trees) :
    verify(primary, target, branch, base, false);
  console.log(JSON.stringify(result));
} catch (error) {
  console.log(JSON.stringify({ status: 'failed', reason: error.message, residual: error.residual }));
  process.exitCode = 1;
}
