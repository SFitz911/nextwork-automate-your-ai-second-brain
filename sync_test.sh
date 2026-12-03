set -e; rm -rf /tmp/syncv /tmp/syncv-backup.git /tmp/syncv-clone; mkdir -p /tmp/syncv/wiki; echo a > /tmp/syncv/wiki/a.md
S="$(cd "$(dirname "$0")" && pwd)/sync.sh"
$S /tmp/syncv /tmp/syncv-backup.git; $S /tmp/syncv /tmp/syncv-backup.git; echo b >> /tmp/syncv/wiki/a.md; $S /tmp/syncv /tmp/syncv-backup.git
n=$(git --git-dir=/tmp/syncv-backup.git rev-list --count main); echo "commits on remote: $n"; [ "$n" = 2 ]
git clone -q /tmp/syncv-backup.git /tmp/syncv-clone && [ "$(wc -l < /tmp/syncv-clone/wiki/a.md)" = 2 ] && rm -rf /tmp/syncv-clone && echo SYNC OK
