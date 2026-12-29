# -*- coding: utf-8 -*-

""" #+begin_org
* ~[Summary]~ :: =PyLib= The facts of the dockerProc capability: where it may be materialized, its pkgd units and
  its programs. Read by dockerProc-cbs.pcs and dockerProc-assemble.cs.
#+end_org """

####+BEGIN: b:py3:cs:file/dblockControls :classification "pyLibPure"
""" #+begin_org
* [[elisp:(org-cycle)][| /Control Parameters Of This File/ |]] :: dblk ctrls classifications=pyLibPure
#+BEGIN_SRC emacs-lisp
(setq-local b:dblockControls t) ; (setq-local b:dblockControls nil)
(put 'b:dblockControls 'py3:cs:Classification "pyLibPure") ; one of cs-mu, cs-u, cs-lib, bpf-lib, pyLibPure
#+END_SRC
#+RESULTS:
: cs-mu
#+end_org """
####+END:

####+BEGIN: b:prog:file/proclamations :outLevel 1
""" #+begin_org
* *[[elisp:(org-cycle)][| Proclamations |]]* :: Libre-Halaal Software --- Part Of BISOS ---  Poly-COMEEGA Format.
** This is Libre-Halaal Software. © Neda Communications, Inc. Subject to AGPL.
** It is part of BISOS (ByStar Internet Services OS)
** Best read and edited  with Blee in Poly-COMEEGA (Polymode Colaborative Org-Mode Enhance Emacs Generalized Authorship)
#+end_org """
####+END:

####+BEGIN: b:prog:file/particulars :authors ("./inserts/authors-mb.org")
""" #+begin_org
* *[[elisp:(org-cycle)][| Particulars |]]* :: This File, Authors, version
** This File: /bisos/git/bxRepos/bisos-pip/dockerProc/py3/bisos/dockerProc/dockerProcCbsInfo.py
** File True Name: /bisos/git/auth/bxRepos/bisos-pip/dockerProc/py3/bisos/dockerProc/dockerProcCbsInfo.py
** Authors: Mohsen BANAN, http://mohsen.banan.1.byname.net/contact
#+end_org """
####+END:

""" #+begin_org
* [[elisp:(org-cycle)][| ~Description~ |]] :: The dockerProc capability: Docker (docker-ce, from Docker's apt repository) and
  Podman (Debian's), which coexist, installed by dockerProcCbs-sbom.pcs (dockerProc-sbom.pcs, then
  podman-sbom.pcs). Planted as the CBM leaf sys/cbm/platform/virt/sysd/dockerProc (bro_rawBisos).
** platformModels: bisos.platform's PlatformModel patterns; never in a container (docker in docker is
   dockerProc's images' business, not a capability of the platform).
** pkgdUnits: the units come with docker-ce and containerd.io; the CBS enables and starts them. Podman is
   daemonless: no unit.
** groups: added by dockerProc-assemble.cs to the platform accounts that get a capability's groups
   (bisos.banna platformAccts: bisos, bystar), through bisos.capability cba_groups (Mohsen, 2026-12-29). The
   docker group is root-equivalent; it lets bisos build the base images (containerImages) without sudo.
** Pure Python: no imports.
#+end_org """

platformModels = ["pure", "host.*", "guest.*"]

pkgdUnits = ["containerd.service", "docker.socket", "docker.service"]

# Created by docker-ce; for bisos.banna platformAccts.capabilityGroupsAccts()
groups = ["docker"]

# (program, the apt package that provides it)
programs = [
    ("docker", "docker-ce-cli"),
    ("dockerd", "docker-ce"),
    ("containerd", "containerd.io"),
    ("podman", "podman"),
    ("crun", "crun"),
    ("newuidmap", "uidmap"),
    ("fuse-overlayfs", "fuse-overlayfs"),
    ("slirp4netns", "slirp4netns"),
    ("pasta", "passt"),
]

# docker CLI plugins: (the command that answers, the apt package)
dockerPlugins = [
    ("docker compose version", "docker-compose-plugin"),
    ("docker buildx version", "docker-buildx-plugin"),
]


####+BEGIN: b:py3:cs:framework/endOfFile :basedOn "classification"
""" #+begin_org
* [[elisp:(org-cycle)][| *End-Of-Editable-Text* |]] :: emacs and org variables and control parameters
#+end_org """

#+STARTUP: showall

### local variables:
### no-byte-compile: t
### end:
####+END:
