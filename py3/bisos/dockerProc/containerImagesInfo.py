# -*- coding: utf-8 -*-

""" #+begin_org
* ~[Summary]~ :: =PyLib= The facts of the containerImages capability: where it may be materialized, who builds,
  which bro_dockerfiles releases are built. Read by containerImages-cbs.pcs and containerImages-assemble.cs.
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
** This File: /bisos/git/auth/bxRepos/bisos-pip/dockerProc/py3/bisos/dockerProc/containerImagesInfo.py
** File True Name: /bisos/git/auth/bxRepos/bisos-pip/dockerProc/py3/bisos/dockerProc/containerImagesInfo.py
** Authors: Mohsen BANAN, http://mohsen.banan.1.byname.net/contact
#+end_org """
####+END:

""" #+begin_org
* [[elisp:(org-cycle)][| ~Description~ |]] :: The containerImages capability: the BISOS base container images of
  bro_dockerfiles, built on a platform that has the dockerProc capability. Planted as the CBM leaf
  sys/cbm/platform/virt/induct/containerImages (bro_rawBisos), after virt/sysd/dockerProc.
** platformModels: those of dockerProc (dockerProcCbsInfo), which the images need.
** builder: the account that builds and owns the images. Docker's images are system-wide, but rootless
   podman's are in the builder's own store (~/.local/share/containers): only the builder's
   rawBuildContainer.cs and podmanProc.spcs see them.
** debReleases: debian/<release> of bro_dockerfiles, each built by one walk of its ftoBranchProc.spcs
   (fto_prepare = containerProc_imageBuild at every leaf, in the branch's dependency order).
** imageStores: (engine, where its images are kept, minimum free GiB before a build); ~ is the builder's
   home. The minimums are estimates, to be tuned after builds on a real platform.
** Pure Python: no imports beyond dockerProcCbsInfo.
#+end_org """

from bisos.dockerProc import dockerProcCbsInfo

platformModels = dockerProcCbsInfo.platformModels

builder = "bisos"

broDockerfiles = "/bisos/git/bxRepos/bxObjects/bro_dockerfiles"

debReleases = ["13"]

# (engine, image store, minimum free GiB)
imageStores = [
    ("docker", "/var/lib/docker", 20),
    ("podman", "~/.local/share/containers", 10),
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
