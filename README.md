Reference:

- https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/
- https://gist.github.com/kasey/ff8b1212565a83e21362aca045922039
- https://github.com/crossplane/crossplane/blob/master/design/proposal-controller-code-generation.md

Steps for installing webapp xrd:
1. Install the k8s-provider `kubectl apply -f k8s-provider/k8s-provider.yaml`
2. Create a service account for the k8s-provider
```
SA=$(kubectl -n crossplane-system get sa -o name | grep k8s-provider | sed -e 's|serviceaccount\/|crossplane-system:|g')
kubectl create clusterrolebinding provider-kubernetes-admin-binding --clusterrole cluster-admin --serviceaccount="${SA}"
```
3. Install the k8s-provider-config `kubectl apply -f k8s-provider/k8s-provider-config.yaml`
4. Install necessary functions
   * Go templating `kubectl apply -f functions/function-go-templating.yaml`
   * Auto-ready `kubectl apply -f functions/function-auto-ready.yaml`
5. Install the xrd `kubectl apply -f webapp-xrd.yaml`
6. Make sure the xrd reaches ready state `kubectl get xrd`
7. Install the composition `kubectl apply -f webapp-composition.yaml`