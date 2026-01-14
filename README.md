Reference:

- https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/
- https://gist.github.com/kasey/ff8b1212565a83e21362aca045922039
- https://github.com/crossplane/crossplane/blob/master/design/proposal-controller-code-generation.md

Updating native objects CRD 
1. Get the openapi yaml `kubectl get --raw /openapi/v3/apis/apps/v1` (Deployments etc) or `kubectl get --raw /openapi/v3/api/v1` (Pods, Nodes) and pipe it to a file `> openapi.json`
2. Update the extractor script to point to the correct component and target file
   - For example `io.k8s.api.core.v1.Node` or `io.k8s.api.core.v1.Pod`
3. `python3 -m venv myenv`
4. `source myenv/bin/activate`
5. `pip install -r requirements.txt`
6. `python extractor.py`
7. `deactivate`