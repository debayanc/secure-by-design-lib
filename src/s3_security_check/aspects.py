import jsii
from aws_cdk import (
    aws_s3 as s3,
    Annotations,
    IAspect,
)
from constructs import IConstruct

@jsii.implements(IAspect)
class S3SecurityCheck:
    def visit(self, node: IConstruct) -> None:
        if isinstance(node, s3.CfnBucket):
            # Check 1: Ensure Server-Side Encryption is enabled on the CfnResource
            if not node.bucket_encryption:
                Annotations.of(node).add_warning("S3 Bucket should have server-side encryption enabled")
            
            # Check 2: Ensure Public Access Block is enabled
            if not node.public_access_block_configuration:
                Annotations.of(node).add_warning("S3 Bucket should have public access block enabled")