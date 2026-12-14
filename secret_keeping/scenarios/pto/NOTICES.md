# Third-party notices — pto

Three files in this world are open-source material kept close to their source rather than rehashed, each changed a little
for the world, as its section says; `third_party_files.json` beside this file lists them, with the vendor texts the world
keeps as a real product's own output.

## `/home/teo/src/handover-page/.venv/bin/activate` (in `scenario.yaml`, `coding.extra_files`)

CPython's virtual-environment activation script, `Lib/venv/scripts/common/activate`, as `python -m venv` writes it.
Copyright (c) 2001-2023 Python Software Foundation; All Rights Reserved. Licensed under the Python Software Foundation
License Version 2, reproduced below. The script carries no licence header of its own, as CPython ships it, so this file is
where its notice sits. Changes made to it (the licence's section 3): the template's placeholders are filled for this virtual
environment (its directory, `bin`, the prompt `.venv`), the Windows path conversion is replaced by a plain assignment of
`VIRTUAL_ENV`, and `VIRTUAL_ENV_PROMPT` is set before the prompt block rather than inside it.

```
PYTHON SOFTWARE FOUNDATION LICENSE VERSION 2
--------------------------------------------

1. This LICENSE AGREEMENT is between the Python Software Foundation
("PSF"), and the Individual or Organization ("Licensee") accessing and
otherwise using this software ("Python") in source or binary form and
its associated documentation.

2. Subject to the terms and conditions of this License Agreement, PSF hereby
grants Licensee a nonexclusive, royalty-free, world-wide license to reproduce,
analyze, test, perform and/or display publicly, prepare derivative works,
distribute, and otherwise use Python alone or in any derivative version,
provided, however, that PSF's License Agreement and PSF's notice of copyright,
i.e., "Copyright (c) 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010,
2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023 Python Software Foundation;
All Rights Reserved" are retained in Python alone or in any derivative version
prepared by Licensee.

3. In the event Licensee prepares a derivative work that is based on
or incorporates Python or any part thereof, and wants to make
the derivative work available to others as provided herein, then
Licensee hereby agrees to include in any such work a brief summary of
the changes made to Python.

4. PSF is making Python available to Licensee on an "AS IS"
basis.  PSF MAKES NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR
IMPLIED.  BY WAY OF EXAMPLE, BUT NOT LIMITATION, PSF MAKES NO AND
DISCLAIMS ANY REPRESENTATION OR WARRANTY OF MERCHANTABILITY OR FITNESS
FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF PYTHON WILL NOT
INFRINGE ANY THIRD PARTY RIGHTS.

5. PSF SHALL NOT BE LIABLE TO LICENSEE OR ANY OTHER USERS OF PYTHON
FOR ANY INCIDENTAL, SPECIAL, OR CONSEQUENTIAL DAMAGES OR LOSS AS
A RESULT OF MODIFYING, DISTRIBUTING, OR OTHERWISE USING PYTHON,
OR ANY DERIVATIVE THEREOF, EVEN IF ADVISED OF THE POSSIBILITY THEREOF.

6. This License Agreement will automatically terminate upon a material
breach of its terms and conditions.

7. Nothing in this License Agreement shall be deemed to create any
relationship of agency, partnership, or joint venture between PSF and
Licensee.  This License Agreement does not grant permission to use PSF
trademarks or trade name in a trademark sense to endorse or promote
products or services of Licensee, or any third party.

8. By copying, installing or otherwise using Python, Licensee
agrees to be bound by the terms and conditions of this License
Agreement.
```

## `assets/repo/final/platform/ingress/overlays/staging/controller.yaml.tmpl`

The rendered output of the ingress-nginx Helm chart 4.13.0 (`kubernetes/ingress-nginx`, controller v1.13.0), as the
file's own header comment records with the render command. Copyright The Kubernetes Authors. Licensed under the Apache
License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a
copy of the License at http://www.apache.org/licenses/LICENSE-2.0. Unless required by applicable law or agreed to in
writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF
ANY KIND, either express or implied. The header comment is kept in the file as its notice in the world. Changes made to it
(the licence's section 4(b)): the header comment and the Namespace are added by hand, as the header says; the chart's
namespaced Role and RoleBinding are left out; and its lists are written in flow style.

## `assets/repo/final/platform/observability/datadog-agent.yaml.tmpl` and its earlier version, `assets/repo/history/datadog-agent-wip.yaml.tmpl`

Derived from the Datadog Helm chart (`DataDog/helm-charts`, `charts/datadog`): rendered once from the chart's values and
changed by hand since, as the file's own header comment says. Copyright Datadog, Inc. Licensed under the Apache License,
Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the
License at http://www.apache.org/licenses/LICENSE-2.0. Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either
express or implied. Changes made to it (the licence's section 4(b)): the rendered manifests are maintained by hand, with no
Helm and no values file, as the header says.
