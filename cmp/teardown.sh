#!/bin/zsh
export AWS_PROFILE=rohit-sandbox AWS_REGION=ap-south-1
for s in Dashboard Monitoring Scheduler Webhook RuntimeIam AgentRuntime Sandbox Backend Data; do
  n=Attoforce-factory-$s-dev
  echo "$(date -u +%T) deleting $n"
  aws cloudformation delete-stack --stack-name $n || { echo "FAILED to start $n"; exit 1; }
  if aws cloudformation wait stack-delete-complete --stack-name $n; then echo "$(date -u +%T) DELETED $n"; else
    echo "$(date -u +%T) STOPPED at $n"; aws cloudformation describe-stack-events --stack-name $n --query "StackEvents[?ResourceStatus=='DELETE_FAILED'].[LogicalResourceId,ResourceStatusReason]" --output text | head -8; exit 1; fi
done
echo ALL_DONE
