import python
import semmle.python.dataflow.new.DataFlow
import semmle.python.dataflow.new.TaintTracking
import semmle.python.Concepts

from SqlExecution exec, DataFlow::ParameterNode p
where
  TaintTracking::localTaint(p, exec.getSql())
select exec, "Possible SQL injection: parameter influences SQL executed here."
