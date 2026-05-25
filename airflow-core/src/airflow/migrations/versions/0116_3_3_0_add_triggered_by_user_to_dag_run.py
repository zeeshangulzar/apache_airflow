#
# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

"""
Add triggered_by_user to dag_run.

Adds a nullable string column to dag_run for storing the user name that
directly triggered the run (distinct from triggering_user_name which is
propagated through chained runs).

On PostgreSQL and MySQL 8+, adding a nullable column without a default is a
metadata-only operation (no table rewrite).

Revision ID: c4d5e6f7a8b9
Revises: a1b2c3d4e5f6
Create Date: 2026-05-25 00:00:00.000000

"""

from __future__ import annotations

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "c4d5e6f7a8b9"
down_revision = "a1b2c3d4e5f6"
branch_labels = None
depends_on = None
airflow_version = "3.3.0"


def upgrade():
    """Add triggered_by_user column to dag_run table."""
    with op.batch_alter_table("dag_run", schema=None) as batch_op:
        batch_op.add_column(sa.Column("triggered_by_user", sa.String(length=512), nullable=True))


def downgrade():
    """Remove triggered_by_user column from dag_run table."""
    with op.batch_alter_table("dag_run", schema=None) as batch_op:
        batch_op.drop_column("triggered_by_user")
